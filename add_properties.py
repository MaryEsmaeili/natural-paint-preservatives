import pandas as pd
import pubchempy as pcp
import requests
import time
from concurrent.futures import ThreadPoolExecutor, as_completed


class ChemScraper:
    """Handles fetching compound information, synonyms, and CAS numbers using PubChem."""

    def get_compound_info(self, compound_name: str) -> dict:
        """Fetch compound properties, CAS number, and classification."""
        try:
            compound = pcp.get_compounds(compound_name, 'name')
            compound = compound[0] if compound else None
            compound_info = {
                "compound_name": compound_name,
                "cas_number": self.get_cas_number(compound_name),
                "classification": self.get_classification(compound_name),
            }
            if compound:
                properties = [
                    "cid", "molecular_formula", "molecular_weight", "canonical_smiles",
                    "inchi", "iupac_name", "exact_mass", "charge"
                ]
                for prop in properties:
                    value = getattr(compound, prop, None)
                    compound_info[prop] = str(value) if value else "NA"
            return compound_info
        except Exception as e:
            print(f"Error fetching compound info for {compound_name}: {e}")
            return {"compound_name": compound_name, "error": str(e)}

    def get_classification(self, compound_name: str) -> str:
        """Fetch classification for a compound using PubChem REST API."""
        url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{compound_name}/classification/JSON"
        response = self.fetch_with_retry(url)
        if response:
            try:
                classifications = response.get("Hierarchies", {}).get("Hierarchy", [])
                if classifications:
                    return classifications[0].get("Description", "NA")
            except Exception as e:
                print(f"Error fetching classification for {compound_name}: {e}")
        return "NA"

    def fetch_with_retry(self, url, retries=5):
        """Handle HTTP requests with retries and exponential backoff."""
        for attempt in range(retries):
            try:
                response = requests.get(url, timeout=10)
                if response.status_code == 200:
                    return response.json()
                elif "PUGREST.ServerBusy" in response.text:
                    print(f"Server busy (attempt {attempt + 1}), retrying...")
                    time.sleep(2 ** attempt)  # Exponential backoff
            except Exception as e:
                print(f"Error fetching data: {e}")
        return None  # Return None if all retries fail

    def get_cas_number(self, compound_name: str, retries: int = 3) -> str:
        """Fetch CAS number for a compound using PubChem REST API."""
        url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{compound_name}/synonyms/JSON"
        response = self.fetch_with_retry(url)
        if response:
            try:
                synonyms = response.get("InformationList", {}).get("Information", [])[0].get("Synonym", [])
                for synonym in synonyms:
                    if self.validate_cas(synonym):
                        return synonym
            except Exception as e:
                print(f"Error processing CAS data for {compound_name}: {e}")
        return "NA"

    @staticmethod
    def validate_cas(cas_number: str) -> bool:
        """Validate CAS number format and checksum."""
        parts = cas_number.split('-')
        if len(parts) != 3:
            return False
        digits, checksum = ''.join(parts[:-1]), parts[-1]
        try:
            calculated_checksum = sum((i + 1) * int(d) for i, d in enumerate(reversed(digits))) % 10
            return int(checksum) == calculated_checksum
        except ValueError:
            return False


class CompoundProcessor:
    """Processes compound information and saves to CSV."""

    def __init__(self, input_file: str, output_file: str):
        self.scraper = ChemScraper()
        self.input_file = input_file
        self.output_file = output_file

    def preprocess_and_clean(self) -> pd.DataFrame:
        """Parse and clean the input file into a DataFrame."""
        cleaned_rows = []
        with open(self.input_file, 'r') as file:
            lines = file.readlines()

        # Fix the header
        header = ["Subject", "Object", "Subject Name", "Object Name", "Score", "Overlap"]

        for line in lines[1:]:
            # Replace mixed spaces/tabs and split into columns
            cleaned_line = line.strip().replace('\t', ' ')
            split_line = cleaned_line.split(maxsplit=5)  # Split into 6 columns max
            if len(split_line) == 6:  # Ensure correct number of columns
                cleaned_rows.append(split_line)
            else:
                print(f"Skipping malformed line: {line}")

        # Convert to DataFrame
        return pd.DataFrame(cleaned_rows, columns=header)

    def process_compounds(self):
        """Load compounds from input file and retrieve their information."""
        try:
            # Preprocess the file into a DataFrame
            data = self.preprocess_and_clean()
            print(f"Available columns: {list(data.columns)}")
            print(f"Sample data: \n{data.head()}")

            # Check if 'Subject Name' column exists
            if 'Subject Name' not in data.columns:
                print(f"Error: 'Subject Name' column not found in the input file.")
                return

            compound_names = data['Subject Name'].dropna().unique()
            print(f"Processing {len(compound_names)} unique compounds...")

            results = []
            with ThreadPoolExecutor(max_workers=10) as executor:
                futures = {executor.submit(self.scraper.get_compound_info, name): name for name in compound_names}
                for future in as_completed(futures):
                    results.append(future.result())

            # Split results into two files
            results_df = pd.DataFrame(results)
            with_cas = results_df[results_df['cas_number'] != "NA"]
            without_cas = results_df[results_df['cas_number'] == "NA"]

            # Save results
            with_cas.to_csv(self.output_file.replace(".csv", "_with_cas.csv"), index=False)
            without_cas.to_csv(self.output_file.replace(".csv", "_without_cas.csv"), index=False)

            print(f"Compounds with CAS saved to {self.output_file.replace('.csv', '_with_cas.csv')}")
            print(f"Compounds without CAS saved to {self.output_file.replace('.csv', '_without_cas.csv')}")

        except Exception as e:
            print(f"Error processing compounds: {e}")


if __name__ == "__main__":
    input_file = 'annot_relation_result_latest.csv'
    output_file = 'enriched_data_with_pubchem_features.csv'

    processor = CompoundProcessor(input_file, output_file)
    processor.process_compounds()
