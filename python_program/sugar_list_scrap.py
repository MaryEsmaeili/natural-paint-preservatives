import requests
from bs4 import BeautifulSoup
import pandas as pd


def main():

    # this is the url where sugar compound list is present
    url = 'https://www.bu.edu/aldolase/HFI/treatment/sugar_table.htm'
    
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')

    sugar_list = []
    table = soup.find('table')

    for row in table.find_all('tr')[1:]:
        columns = row.find_all('td')
        if columns:
            sugar_name = columns[0].text.strip()
            if len(sugar_name) > 0:
                # lowercasing the sugar name
                sugar_list.append(sugar_name.casefold())

    # apart from upper list, these are also sugar compound
    sugar_terms = [
        'arabinose', 'cellobiose', 'ribose', 'starch', 'galactose', 'cellulose', 'glucan',
        'lactulose', 'trehalose', 'glucosamine', 'chitin', 'd-glucosamine', 'melibiose'
    ]
    sugar_list.extend(sugar_terms)

    df = pd.DataFrame({'Sugar_based_Compound_list': sugar_list})
    df.to_csv('last_filteration/sugar_list.csv', index=False)


if __name__ == "__main__":
    main()
