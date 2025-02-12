import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

 # These data are colected manually by checking the files after each steps
data = {
    "Filter Criteria": [
        "Initial Data", "Single relationship with bacteria", 
        "Chemical properties from PubChem", "Molecular weight", 
        "EU and NL biocide", "Sugar Compounds", 
        "Hazardous chemicals", "Antifungal Agent and Medicine"
    ],
    "Number of Compounds": np.log([11102, 1270, 1189, 1099, 665, 636, 618, 603])
}

df = pd.DataFrame(data)

plt.figure(figsize=(10,6))
plt.barh(df['Filter Criteria'], df['Number of Compounds'], color='skyblue')
plt.xlabel('Number of Compounds (log scale)')
plt.ylabel('Name of the steps')
plt.title('Number of Compounds and Their Filtration Criteria')

plt.gca().invert_yaxis()  #
plt.tight_layout()
plt.savefig('compounds_after_filteration.png')