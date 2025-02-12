from preprocessing_class import Preprocessing
from rdkit.Chem import DataStructs
import argparse
import pandas as pd

def args_parser():
    """Parses command-line arguments for the file path and fingerprinttype """
    parser = argparse.ArgumentParser(
        description=" Getting file path and fingerprinttype")
    parser.add_argument('--file', type=str, required=True,
                        help="File path")
    parser.add_argument('--ftype', type=str, required=True,
                        help="FingerprintType")
    parser.add_argument('--processed', type=str, required=True, help="Processed file output path")
    parser.add_argument('--fingerprint', type=str, required=True, help="Fingerprint file output path")
    parser.add_argument('--chemprop', type=str, required=True, help="Chemical property file output path")

    args = parser.parse_args()

    return args

def preprocessin_ongo(df, finger_print_type):
    p_df = Preprocessing(df)
    p_df.remove_invalid_smile()
    p_df.convert_smile_to_mol()
    p_df.finger_print_add(fingerprint_type = finger_print_type)
    fp_df = p_df.get_fp_csmile_df()
    chem_prop_df = p_df.get_mole_prop_df()
    return p_df.df, fp_df, chem_prop_df

def main():
    
    args = args_parser()
    file_path = args.file
    finger_print_type = args.ftype
    df = pd.read_csv(file_path, sep= ',')
    # keep only the molecule_name and ocmpound columns
    df = df = df[['Compound Name', 'Canonical SMILES']]
    
    
    processed_df, fp_df, chem_prop_df = preprocessin_ongo(df,finger_print_type)
    
    processed_df_n = f"processed_df_{finger_print_type}"
    fingerprint_df_n = f"fingerprint_df_{finger_print_type}"
    chem_prop_df_n = f"chem_prop_df_{finger_print_type}"
    
    # converted the the ExplicitBitVect objects to bit strings before saving
    processed_df['FingerPrint'] = processed_df['FingerPrint'].apply(lambda fp: fp.ToBitString())

    
    # processed_df.to_csv(snakemake.output.processed_df_n, index = False)
    # fp_df.to_csv(snakemake.output.fingerprint_df_n, index = False)
    # chem_prop_df.to_csv(snakemake.output.chem_prop_df_n, index = False)
    
    processed_df.to_csv(args.processed, index = False)
    fp_df.to_csv(args.fingerprint, index = False)
    chem_prop_df.to_csv(args.chemprop, index = False)

if __name__ == '__main__':
    main()
