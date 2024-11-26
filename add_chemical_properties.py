import pandas as pd
import pubchempy as pcp
import requests
import csv
import time
from concurrent.futures import ThreadPoolExecutor

class ChemScraper:
    """Handles fetching compound information, synonyms, and CAS numbers using PubChem."""

    def get_compound_pubchempy(self, compound_name: str):
        """Retrieve compound object using PubChemPy."""
        compound = pcp.get_compounds(compound_name, 'name')
        if compound and isinstance(compound, list):
            compound = compound[0]
        return compound

    def get_cas_number(self, compound_name: str, retries: int = 3) -> str:
        """Fetch CAS number for a compound using PubChem."""
        url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{compound_name}/synonyms/JSON"
        for attempt in range(retries):
            try:
                response = requests.get(url, timeout=10)
                if response.status_code == 200:
                    data = response.json()
                    synonyms = data.get("InformationList", {}).get("Information", [])[0].get("Synonym", [])
                    for synonym in synonyms:
                        if self.validate_cas(synonym):
                            return synonym
                if attempt < retries - 1:
                    time.sleep(2 ** attempt)  # Exponential backoff
            except Exception as e:
                print(f"Error fetching CAS number for {compound_name} (attempt {attempt + 1}): {e}")
        return "NA"

    def get_synonym_pubchempy(self, syn_name):
        """Retrieve synonyms for a compound using PubChemPy."""
        cid = pcp.get_synonyms(syn_name, 'name')[0]['CID']
        compound = pcp.Compound.from_cid(cid)
        return compound

    def get_synonym_from_web(self, compound):
        """Retrieve synonyms using PubChem's REST API."""
        chem_session = requests.Session()
        base_url = "https://pubchem.ncbi.nlm.nih.gov/rest/autocomplete/compound/"
        output_format = 'json'
        limit = 'limit=1'
        try:
            results = chem_session.post(base_url + f"{compound}/{output_format}?{limit}")
            js = results.json()
            if 'dictionary_terms' in js.keys():
                return js['dictionary_terms']['compound'][0]
            else:
                return False
        except Exception as e:
            print(f"Error fetching synonyms for {compound}: {e}")
            return False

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

    def get_compound_info(self, c_id: str, c_name: str, compound) -> dict:
        """Extract detailed properties of a compound and retrieve CAS number."""
        properties_to_retrieve = [
            "cid", "molecular_formula", "molecular_weight", "canonical_smiles",
            "isomeric_smiles", "inchi", "inchikey", "iupac_name",
            "xlogp", "exact_mass", "monoisotopic_mass", "tpsa",
            "complexity", "charge", "h_bond_donor_count", "h_bond_acceptor_count",
            "rotatable_bond_count", "heavy_atom_count", "isotope_atom_count",
            "atom_stereo_count", "defined_atom_stereo_count", "undefined_atom_stereo_count",
            "bond_stereo_count", "defined_bond_stereo_count", "undefined_bond_stereo_count",
            "covalent_unit_count", "volume_3d"
        ]

        compound_info = {'compound_ID': c_id, 'compound_name': c_name}

        # Retrieve CAS number
        cas_number = self.get_cas_number(c_name)
        compound_info['cas_number'] = cas_number

        # Retrieve other properties
        for prop in properties_to_retrieve:
            value = getattr(compound, prop, None)
            compound_info[prop] = str(value) if value is not None else "NA"

        return compound_info


class CompoundProcessor:
    """Processes compound information, synonyms, and saves to CSV."""

    def __init__(self, input_file: str, output_file: str):
        self.scraper = ChemScraper()
        self.input_file = input_file
        self.output_file = output_file
        self.error_log = []

    def preprocess_file(self) -> str:
        """Preprocess the file to remove surrounding quotes and handle proper delimiters."""
        preprocessed_file = 'preprocessed_input.csv'
        with open(self.input_file, 'r') as infile, open(preprocessed_file, 'w') as outfile:
            for line in infile:
                cleaned_line = line.strip().strip('"')  # Remove surrounding quotes
                outfile.write(cleaned_line + '\n')
        return preprocessed_file

    def process_compounds(self):
        """Load, process, and save compound data."""
        # Preprocess the file
        clean_file = self.preprocess_file()

        # Load the preprocessed file
        data = pd.read_csv(clean_file, delimiter='\t', quoting=csv.QUOTE_NONE)
        print(f"Available columns in the input file: {list(data.columns)}")  # Debugging line

        if 'Subject Name' not in data.columns:
            print("Error: 'Subject Name' column not found in the input file.")
            print("Available columns are: ", list(data.columns))
            return

        # Create compounds dictionary
        compounds_dict = data['Subject Name'].dropna().to_dict()
        compounds_lib = {}

        for com_id in compounds_dict.keys():
            print(f"retrieving info for compound \t{compounds_dict[com_id]}")
            try:
                com_info = self.scraper.get_compound_info(
                    com_id,
                    compounds_dict[com_id],
                    self.scraper.get_compound_pubchempy(compounds_dict[com_id])
                )
                synonyms = self.scraper.get_synonym_from_web(compounds_dict[com_id])
                if synonyms:
                    print(f"Synonyms for {compounds_dict[com_id]}: {synonyms}")
                if com_info:
                    compounds_lib[com_id] = com_info
            except Exception as e:
                print(f"Error processing compound {compounds_dict[com_id]}: {e}")
                self.error_log.append(compounds_dict[com_id])

        # Save results to CSV
        if compounds_lib:
            result_df = pd.DataFrame(compounds_lib.values())
            result_df.to_csv(self.output_file, index=False)
            print(f"Compound information saved to {self.output_file}")

        # Save error log
        if self.error_log:
            with open("missing_cas_log.txt", "w") as log_file:
                log_file.write("\n".join(self.error_log))
            print("Missing compounds log saved to 'missing_cas_log.txt'")

if __name__ == "__main__":
    input_file = 'annot_relation_result_latest.csv'
    output_file = 'enriched_data_with_pubchem_features.csv'

    processor = CompoundProcessor(input_file, output_file)
    processor.process_compounds()
