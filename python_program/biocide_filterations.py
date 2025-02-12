import pandas as pd

class BiocidesFilterations:
    def __init__(self, df, eu_biocide_file_path, nl_biocide_file_path) -> None:
        self.df = df
        self.cas_not_found_filteration()
        self.biocide_eu = self.read_eu_biocide(eu_biocide_file_path)
        self.biocide_nl = self.read_nl_biocide(nl_biocide_file_path)
       
        self.filter_eu_biocides()
        self.filter_nl_biocides()
    def cas_not_found_filteration(self):
        not_found = self.df['CAS Number'] == 'Not Found'
        print(not_found)
        self.df = self.df[~not_found]
    def read_eu_biocide(self, file_path):
         df = pd.read_excel(file_path, skiprows=1)
         df.dropna(inplace=True)
         return df
    
    def read_nl_biocide(self, file_path):
        return pd.read_csv(file_path, delimiter='\t')
    
    def filter_eu_biocides(self):
        self.df['valid'] = self.df['CAS Number'].isin(self.biocide_eu['CAS no.'].tolist())
        print(self.df.shape[0])
        print(self.df[self.df['valid']])
        self.df = self.df[~self.df['valid']]
        self.df = self.df.drop(columns = 'valid')
        print(self.df.shape[0])

    def filter_nl_biocides(self):
        self.df['valid'] = self.df['CAS Number'].isin(self.biocide_nl['cas'].tolist())
        print(self.df[self.df['valid']])
        self.df = self.df[~self.df['valid']]
        self.df = self.df.drop(columns = 'valid')
        print(self.df.shape[0])
        print(self.df['CAS Number'])
        
