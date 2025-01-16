import pandas as pd
import numpy as np

def main():
    
    butina_rdkit = pd.read_csv('results/Butina_labels_rdkit.csv')
    butina_morgan = pd.read_csv('results/Butina_labels_morgan.csv')
    filter_df = pd.read_csv('../filtered.csv', sep =',')
    
    #adding cluster label with the data
    filter_df['Butina_RDKIT_fingerprint'] = butina_rdkit['cluster']
    filter_df['Butina_Morgan_fingerprint'] = butina_morgan['cluster']
    filter_df.to_csv('cluster_label_with_data/cluster_label_with_data.csv')
    print(filter_df)

if __name__ =="__main__":
    main()
    

