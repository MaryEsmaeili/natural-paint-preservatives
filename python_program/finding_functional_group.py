import pandas as pd
from rdkit import Chem

def find_functional_groups(smiles, priority_order, functional_group_smarts):
    try:
        mol = Chem.MolFromSmiles(smiles)
        if not mol:
            return "Invalid SMILES"

        # Check each functional group in priority order
        for group in priority_order:
            if group in functional_group_smarts:
                smarts = functional_group_smarts[group]
                pattern = Chem.MolFromSmarts(smarts)
                if mol.HasSubstructMatch(pattern):
                    return (group, functional_group_smarts[group])
        return "No matching functional group found"
    except Exception as e:
        return f"Error: {e}"


def main():
    new_filtered_data = pd.read_csv(
        'last_filteration/after_antifungal_agent_filteration.csv')
    functional_group_smarts = {
        # 'c1ccc(O)c1',  # Hydroxy group on aromatic ring
        'Phenolic': '[OX2H][cX3]:[c]',
        'Terpene': 'C=CC',  # Simplified representation of terpenes
        'Peptide Bond': 'C(=O)N',  # Peptide bond
        'Fatty Acid': 'CCCCCC(C(=O)O)',  # Long-chain fatty acid
        'Organic Acid': 'C(=O)O',  # Carboxylic acid group
        # Peptide bond 
        'Bacteriocin': 'C(=O)N',
        # Sugars (part of polysaccharides)
        'Polysaccharide': 'C1(CO)O[C@@H](O)[C@@H](O)[C@@H](O)[C@@H](O)C1',

        # Additional functional groups
        'Alcohol': '[OX2H]',  # Hydroxyl group
        'Aldehyde':  '[CX3H1](=O)[#6]',  # -al Aldehyde group
        'Ketone': '[#6][CX3](=O)[#6]',  # Ketone group
        'Amine': '[NX3]',  # Amino group
        'Primary Amine': '[NX3H2]',  # Primary amine
        'Secondary Amine': '[NX3H1]',  # Secondary amine
        'Tertiary Amine': '[NX3H0]',  # Tertiary amine
        'Amide': 'C(=O)N',  # Amide bond
        'Ester': 'C(=O)O',  # Ester group
        'Nitrile': 'C#N',  # Nitrile group
        'Nitro': '[NX4+0]([O-])=O',  # Nitro group
        'Halide': '[Cl,Br,F,I]',  # Halogen (any)

        # Aromatic/heterocyclic classes
        'Aromatic': 'c1ccccc1',  # Benzene ring
        'Pyridine': 'c1ccncc1',  # Pyridine (heterocyclic)
        'Furan': 'c1ccoc1',  # Furan (heterocyclic)
        'Pyrrole': 'c1ccn1',  # Pyrrole (heterocyclic)
        'Imidazole': 'c1ncnc1',  # Imidazole (heterocyclic)

        # Natural product-like groups
        # Flavonoid (phenolic compounds)
        'Flavonoid': 'c1ccc2c(c1)cc(c(c2O)O)',
        'Alkaloid': 'c1cc[nH]c2c1cccc2',  # Alkaloid (e.g., quinolines)
        # Lactone ring (cyclic esters)
        'Lactone': 'C(=O)O[C@H]1[C@@H](O)[C@H](O)[C@H](C1O)C(=O)O',
        # Saponin-like structures
        'Saponin': 'C1CCCCC1[C@H](O)[C@H](O)[C@H](O)C(=O)O',

        # Additional bioactive classes
        # Steroidal structure
        'Steroid': 'C1CCC2C(C1)C3CCC4C2C5C6C7C3C4C5C6C7',
        # Carbohydrates (sugars)
        'Carbohydrate': 'C(CO)C(CO)C(CO)C(CO)C(CO)C(CO)O',
        # Terpenoid (simplified)
        'Terpenoid': 'C(CO)C(CO)C(CO)C(CO)C(CO)C(CO)C(CO)C(CO)',

        # Miscellaneous groups
        'Isocyanate': '[N]=[C]=[O]',  # Isocyanate group
        'Thiol': '[CX4][SX2H]',  # Thiol group
        'Sulfone': 'C(=O)S(=O)C',  # Sulfone group
        'Phosphate': 'P(=O)(O)O',  # Phosphate group
        'Fluoride': 'C-F',  # Fluoride (C-F bond)
        'Chloride': 'C-Cl',  # Chloride (C-Cl bond)
        'Bromide': 'C-Br',  # Bromide (C-Br bond)
        'Iodide': 'C-I',  # Iodide (C-I bond)

        # Polymers and complex biomolecules
        # Simplified representation of a polymer chain
        'Polymer': '[C]C[C]C[C]C',
        'Protein': '[NX3][C](=[OX1])[NX3]',  # Peptides / proteins
        # Simple representation of enzyme-active site
        'Enzyme': 'C(N)C(=O)[C@H](O)C(=O)O',

        # Bioactive compounds and mixtures
        # Simplified terpene-like structure
        'Essential Oil': '[CX3](=C)[CX3](=C)[CX3](C)',
        'Plant Extract': '[c][OH]',  # Aromatic ring with a hydroxyl group

        # Xanthine core structure
        'Xanthine': 'O=c1[nH]c(=O)c2[nH][nH]c2[nH]1',
        'Thiazole': 'c1cscn1',  # Thiazole ring
        'Thiadiazole': 'c1nncs1',  # Thiadiazole ring
        'Triazole': 'c1cn[nH]n1',  # Triazole ring
        'Coumarin': 'O=c1ccc2ccccc2o1',  # Coumarin core

        # === Sulfa Drug Related ===
        'Sulfonamide': 'NS(=O)(=O)',  # Sulfonamide group
        'Sulfisoxazole': 'c1oc(ns1)S(=O)(=O)N',  # Sulfisoxazole-like structure

        # === Amine Variations ===
        'N-halamine': '[NX3][X]',  # Where X is halogen
        'Diphenylamine': 'c1ccc(cc1)Nc2ccccc2',  # Diphenylamine structure
        'Naphthylamine': 'c1cccc2c(cccc12)N',  # Naphthylamine structure

        # === Complex Nitrogen Systems ===
        'Guanine': 'N1C=NC2=C1C(=O)NC(=N2)N',  # Guanine structure
        'Methylguanine': 'CN1C=NC2=C1C(=O)NC(=N2)N',  # Methylated guanine

        # === Sulfur Compounds ===
        'Thiol-disulfide': 'CSS(=O)(=O)',  # Thiol-disulfide bridge

        # === Natural Compounds ===
        'Isoflavone': 'O=c1c(-c2ccccc2)coc2ccccc12',  # Isoflavone core
        # Porphyrin core
        'Porphyrin': '[nH]1c(cc2)c(c1)c1c(c2)c(cc2)[nH]c(c12)cc1[nH]c(c1)cc1[nH]1',

        # === Drug-specific Groups ===
        'Benzothiazole': 'c1ccc2c(c1)sc[nH]2',  # Benzothiazole structure
        # Triazolothiadiazole structure
        'Triazolothiadiazole': 'c1nnc2c(s1)nn[nH]2',

        
        # Methylxanthine structure
        'Methylxanthine': 'CN1C=NC2=C1C(=O)NC(=O)N2',
        'Spermine': 'NCCCNCCCCNCCCN',  # Spermine structure
    }


    priority_order = [
        # Highest Priority - Acids and Derivatives
        'Carboxylic_acid',
        'Sulfonic_acid',
        'Phosphoric_acid',
        'Carboxylic_ester',
        'Carboxylic_anhydride',
        'Carbothioic_acid',
        'Sulfonic_ester',
        'Phosphoric_ester',
        'Lactone',
        'Lactam',

        # Carbonyl Compounds
        'Aldehyde',
        'Ketone',
        'Acetal',
        'Hemiacetal',
        'Ketal',
        'Hemiketal',

        # Halogen Compounds (decreasing atomic number)
        'Alkyliodide',
        'Alkylbromide',
        'Alkylchloride',
        'Alkylfluoride',
        'Aryl_halide',
        # Biomolecules
        'Protein',
        'Peptide',
        'Carbohydrate',
        'Polysaccharide',
        'Nucleic_acid',
        'Lipid',
        'Fatty_acid',
        # Alcohols and Derivatives
        'Alcohol',
        'Primary_alcohol',
        'Secondary_alcohol',
        'Tertiary_alcohol',
        'Phenol',
        'Enol',

        # Ethers and Sulfur Analogs
        'Dialkylether',
        'Alkylarylether',
        'Diarylether',
        'Dialkylthioether',
        'Alkylarylthioether',
        'Diarylthioether',

        # Amines and Derivatives
        'Primary_aliph_amine',
        'Secondary_aliph_amine',
        'Tertiary_aliph_amine',
        'Primary_arom_amine',
        'Secondary_arom_amine',
        'Tertiary_arom_amine',
        'Quaternary_aliph_ammonium',
        'Amide',
        'Imide',
        'Imine',

        # Multiple Bonds
        'Alkyne',
        'Alkene',
        'Allene',
        'Conjugated_diene',

        # Heterocycles (decreasing ring size)
        'Seven_membered_heterocycle',
        'Six_membered_heterocycle',
        'Five_membered_heterocycle',
        'Four_membered_heterocycle',
        'Three_membered_heterocycle',

        # Specific Heterocycles
        'Pyridine',
        'Pyrrole',
        'Furan',
        'Thiophene',
        'Imidazole',
        'Oxazole',
        'Thiazole',
        'Pyrazole',

        # Complex Natural Products
        'Steroid',
        'Alkaloid',
        'Terpene',
        'Terpenoid',
        'Flavonoid',
        'Saponin',



        # Other Functional Groups
        'Thiol',
        'Sulfone',
        'Sulfoxide',
        'Phosphate',
        'Phosphonate',
        'Phosphine',
        'Nitrile',
        'Isocyanate',
        'Isothiocyanate',
        'Nitro',

        # Special Categories
        'Enzyme',
        'Bacteriocin',
        'Essential_oil',
        'Plant_extract',
        'Polymer'
    ]

    new_filtered_data = pd.read_csv(
        'last_filteration/after_antifungal_agent_filteration.csv')

    new_filtered_data['Functional_Groups'] = new_filtered_data['Canonical SMILES'].apply(
        lambda x: find_functional_groups(
            x, priority_order, functional_group_smarts)
    )
    new_filtered_data.to_csv(
        'last_filteration/with_functional_groups.csv', index=False)

    filtered_data = pd.read_csv('last_filteration/with_functional_groups.csv')
    compounds_groups = new_filtered_data[
        filtered_data['Functional_Groups'] == 'No matching functional group found']
    print(len(compounds_groups['Compound Name'].tolist()))

if __name__ == "__main__":
    main()
