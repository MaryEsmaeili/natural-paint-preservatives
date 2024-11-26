import requests
import pubchempy as pcp
import os.path


class ChemScraper:

    def get_compound_pubchempy(self, compound_name):
        compound = pcp.get_compounds(compound_name, 'name')
        if compound and isinstance(compound, list):
            compound = compound[0]
        return compound

    def get_synonym_pubchempy(self, syn_name):
        cid = pcp.get_synonyms(syn_name, 'name')[0]['CID']
        compound = pcp.Compound.from_cid(cid)
        return compound

    def get_synonym_from_web(self, compound):
        chem_session = requests.Session()
        base_url = "https://pubchem.ncbi.nlm.nih.gov/rest/autocomplete/compound/"
        output_format = 'json'
        limit = 'limit=1'
        my_url = base_url + f"{compound}/{output_format}/{limit}"
        results = chem_session.post(base_url + f"{compound}/{output_format}?{limit}")
        js = results.json()
        if 'dictionary_terms' in js.keys():
            return js['dictionary_terms']['compound'][0]
        else:
            return False


    def get_compound_info(self, id, our_name, compound):
        properties_to_retrieve = [
            "cid", "molecular_formula", "molecular_weight", "canonical_smiles",
            "isomeric_smiles", "inchi", "inchikey", "iupac_name",
            "xlogp", "exact_mass", "monoisotopic_mass", "tpsa",
            "complexity", "charge", "h_bond_donor_count",
            "h_bond_acceptor_count", "rotatable_bond_count",
            "heavy_atom_count", "isotope_atom_count", "atom_stereo_count",
            "defined_atom_stereo_count", "undefined_atom_stereo_count",
            "bond_stereo_count", "defined_bond_stereo_count",
            "undefined_bond_stereo_count", "covalent_unit_count",
            "volume_3d", "x_steric_quadrupole_3d", "y_steric_quadrupole_3d",
            "z_steric_quadrupole_3d", "feature_count_3d",
            "feature_acceptor_count_3d", "feature_donor_count_3d",
            "feature_anion_count_3d", "feature_cation_count_3d",
            "feature_ring_count_3d", "feature_hydrophobe_count_3d",
            "conformer_model_rmsd_3d", "effective_rotor_count_3d",
            "conformer_count_3d"
        ]

        compound_info = {'compound_ID': id, 'compound_name': our_name}

        for prop in properties_to_retrieve:
            value = getattr(compound, prop, None)
            compound_info[prop.title().lower()] = str(value) if value is not None else "NA"
        return compound_info


class ChemInfoRetriever:

    def __init__(self, compound_lib_filepath='', ignore_compound_filepath='', flex_search=False):
        self.scraper = ChemScraper()
        self.flex_search = flex_search
        self.error_log = ''
        self.ignore_compound_file = ignore_compound_filepath

        if os.path.isfile(compound_lib_filepath):
            self.compound_lib_file = compound_lib_filepath
        else:
            self.compound_lib_file = 'PubChem_lib.txt'



    def collected_compound_info(self, c_id, c_name):
        # fetch compound from chemdb
        compound = self.scraper.get_compound_pubchempy(c_name)
        if self.flex_search:
            if not compound:
                # alternative url-route
                synonym = self.scraper.get_synonym_from_web(c_name)
                if synonym:
                    compound = self.scraper.get_synonym_pubchempy(synonym)

        if compound:
            c_info = self.scraper.get_compound_info(c_id, c_name, compound)
            return c_info
        else:
            self.error_log += f"{c_id}\t{c_name}\n"
            print(f"Could not retrieve compound information for \t{c_id}\t{c_name}")
            return False

    def read_compound_file(self, compound_file):
        compounds_dict = dict()
        with open(compound_file, 'r') as f:
            for line in f:
                elements = line.strip().split("\t")
                compounds_dict[elements[0]] = elements[1]
        return compounds_dict

    def write_compound_info(self, c_info_dict, c_lib_file):
        if os.path.isfile(self.compound_lib_file):
            with open(c_lib_file, 'a') as file_hand_out:
                file_hand_out.write('\t'.join(c_info_dict.values()) + '\n')
        else:
            with open(c_lib_file, 'w') as file_hand_out:
                file_hand_out.write('\t'.join(c_info_dict.values()) + '\n')

    def cross_ref_and_retrieve(self, compounds_dict):
        # compounds_dict should be formatted as: TenWise_concept_id: compound_name
        if os.path.isfile(self.compound_lib_file):
            compounds_lib = self.read_compound_file(self.compound_lib_file)
        else:
            compounds_lib = dict()

        compounds_lib = self.read_compound_file(self.compound_lib_file)
        if os.path.isfile(self.ignore_compound_file):
            ignore_lib = self.read_compound_file(self.ignore_compound_file)
        else:
            ignore_lib = dict()

        for com_id in compounds_dict.keys():
            if com_id not in compounds_lib.keys():
                if compounds_dict[com_id] not in ignore_lib.values():
                    print(f"retrieving info for compound \t{compounds_dict[com_id]}")
                    com_info = self.collected_compound_info(com_id, compounds_dict[com_id])
                    if com_info:
                        self.write_compound_info(com_info, self.compound_lib_file)

        with open('chemScraper_missed_compounds.txt', 'w') as error_hand:
            error_hand.write(self.error_log)


if __name__ == "__main__":
    
    missing_compound_file = '/Users/jasperbosman/Desktop/biocides.txt'
    chem_lib = '/Users/jasperbosman/Desktop/biocides_chem_info.txt'
    
    sc = ChemInfoRetriever(chem_lib)
    
    compounds_dict = sc.read_compound_file(missing_compound_file)
    compounds_lib = sc.read_compound_file(chem_lib)
    #
    for com_id in compounds_dict.keys():
        if com_id not in compounds_lib.keys():
            print(f"retrieving info for compound \t{compounds_dict[com_id]}")
            com_info = sc.collected_compound_info(com_id, compounds_dict[com_id])
            if com_info:
                sc.write_compound_info(com_info, chem_lib)
