import csv
import pubchempy as pcp
import requests
import pandas as pd


class CompoundSynonymFinder:
    """
    A class to find synonyms for chemical compounds using PubChemPy and PubChem's web API.
    """

    def __init__(self):
        pass

    def get_synonym_pubchempy(self, compound_name):
        """
        Retrieves a synonym for the compound using PubChemPy.
        """
        try:
            compounds = pcp.get_compounds(compound_name, 'name')
            if compounds:
                compound = compounds[0]
                synonyms = pcp.get_synonyms(compound.cid, 'cid')
                if synonyms:
                    return synonyms[0]['Synonym'][0] if 'Synonym' in synonyms[0] else None
            return None
        except Exception as e:
            print(f"PubChemPy error for '{compound_name}': {e}")
            return None

    def get_synonym_from_web(self, compound_name):
        """
        Retrieves a synonym for the compound using PubChem's web API.
        """
        try:
            base_url = "https://pubchem.ncbi.nlm.nih.gov/rest/autocomplete/compound/"
            query_url = f"{base_url}{compound_name}/json?limit=5"
            response = requests.get(query_url)
            response.raise_for_status()
            data = response.json()

            if 'dictionary_terms' in data and 'compound' in data['dictionary_terms']:
                return data['dictionary_terms']['compound'][0]  # Return the first synonym
            return None
        except Exception as e:
            print(f"Web API error for '{compound_name}': {e}")
            return None

    def find_synonym(self, compound_name):
        """
        Finds a synonym for the given compound name using both PubChemPy and the web API.
        """
        synonym = self.get_synonym_pubchempy(compound_name)
        if synonym:
            return synonym

        synonym = self.get_synonym_from_web(compound_name)
        return synonym if synonym else "Not Found"


class CompoundNameRetriever:

    def __init__(self):
        self.synonym_finder = CompoundSynonymFinder()

    def read_compound_names(self, compound_file):
        """
        Reads compound names from a CSV file. Sanitizes headers and removes empty columns.
        """
        try:
            data = pd.read_csv(compound_file)
            print(data)
            # Remove empty or unnamed columns
            data = data.loc[:, ~data.columns.str.contains('^Unnamed')]
            print("Filtered Columns:", data.columns.tolist())  # Debugging

            # Ensure column names are stripped of whitespace
            data.columns = data.columns.str.strip()

            # Extract compound names and return them as a list
            if 'Compound Name' in data.columns:
                return data['Compound Name'].tolist()
            else:
                raise KeyError("Column 'Compound Name' not found in the CSV file.")
        except Exception as e:
            print(f"Error reading compound file: {e}")
            return []

    def get_compound_properties(self, compound_names):
        """
        Retrieves detailed properties for a list of compound names, including CAS number.
        """
        compound_details = []
        for name in compound_names:
            try:
                # Find a synonym for the compound
                name = name.casefold()
                synonym = self.synonym_finder.find_synonym(name)

                # Try to retrieve the compound using the original name or synonym
                compound = pcp.get_compounds(name, 'name')
                if not compound and synonym != "Not Found":
                    compound = pcp.get_compounds(synonym, 'name')

                compound = compound[0] if compound else None

                if compound:
                    # Retrieve CAS number from synonyms (if available)
                    cas_number = self.get_cas_number(compound.cid)

                    compound_details.append({
                        'Compound Name': name,
                        'Synonym': synonym,
                        'CAS Number': cas_number,
                        'CID': compound.cid,
                        'Molecular Formula': compound.molecular_formula,
                        'Molecular Weight': compound.molecular_weight,
                        'Canonical SMILES': compound.canonical_smiles,
                        'Isomeric SMILES': compound.isomeric_smiles,
                    })
                else:
                    compound_details.append(self._not_found_entry(name, synonym))
            except Exception as e:
                print(f"Error processing compound '{name}': {e}")
                compound_details.append(self._not_found_entry(name, "Not Found", error=f"Error: {e}"))
        return compound_details

    def get_cas_number(self, cid):
        """
        Retrieves the CAS number for a compound using its CID from PubChem.
        """
        try:
            properties = pcp.Compound.from_cid(cid).synonyms
            for synonym in properties:
                if synonym and synonym.replace("-", "").isdigit():  # Match CAS-like pattern
                    return synonym
            return "Not Found"
        except Exception as e:
            print(f"Error fetching CAS number for CID {cid}: {e}")
            return "Not Found"

    def _not_found_entry(self, name, synonym, error="Not Found"):
        """
        Returns a default dictionary for not-found compounds.
        """
        return {
            'Compound Name': name,
            'Synonym': synonym,
            'CAS Number': error,
            'CID': error,
            'Molecular Formula': error,
            'Molecular Weight': error,
            'Canonical SMILES': error,
            'Isomeric SMILES': error,
        }

    def write_with_properties(self, output_file, compound_details):
        """
        Writes compound details to a new CSV file.
        """
        try:
            # Write to CSV
            fieldnames = ['Compound Name', 'Synonym', 'CAS Number', 'CID', 'Molecular Formula', 
                          'Molecular Weight', 'Canonical SMILES', 'Isomeric SMILES']
            with open(output_file, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(compound_details)
            print(f"Compound details saved to {output_file}.")
        except Exception as e:
            print(f"Error writing to file: {e}")


# Main section
if __name__ == "__main__":
    compound_file_path = 'last_try/merged_data2.csv'  # Input file
    output_file_path = 'last_try/compound_properties.csv'  # Output file

    retriever = CompoundNameRetriever()

    # Read compound names
    compound_names = retriever.read_compound_names(compound_file_path)

    if compound_names:
        # Get compound properties
        print("Retrieving Compound Properties...")
        compound_details = retriever.get_compound_properties(compound_names)

        # Write results to a new CSV file
        retriever.write_with_properties(output_file_path, compound_details)
    else:
        print("No compound names found. Please check your input file.")
