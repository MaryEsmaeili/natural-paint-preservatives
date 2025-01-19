import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import plotly.express as px
import re

def min_max_scaling_column(df, column_name):
    values = df[column_name]
    min_value = values.min()
    max_value = values.max()
    
    df[column_name + '_scaled'] = (values - min_value) / (max_value - min_value)
    
    return df


def main():
    # G = nx.Graph()
    new_filtered_data = pd.read_csv('last_filteration/after_hazzard_chem_filteration.csv')
    
    
    # checking the synonyms:
    
    new_filtered_data['Synonym'] = new_filtered_data['Synonym'].apply(lambda x: x.casefold())
    
    new_filtered_data['Synonym_compound_name_same'] = new_filtered_data['Compound Name'].isin(new_filtered_data['Synonym'])
    
    
    print(new_filtered_data['Synonym'])
    f = new_filtered_data[new_filtered_data['Synonym_compound_name_same'] == True]
    
    
    kiem_list = [k for k in new_filtered_data['CompoundID'] if re.match(r'KIEM_.*', k)]
    print(len(kiem_list))
    kiewm_df =new_filtered_data[new_filtered_data['CompoundID'].isin(kiem_list)]
    print(kiewm_df['Compound Name'].tolist())
    
    
    
    search_compounds = [
        'Anidulafungin', 'Amorolfine', 'Amphotericin B', 'Caspofungin', 'Ciclopirox', 'Clotrimazole', 
        'Fluconazole', 'Flucytosine', 'Griseofulvin', 'Itraconazole', 'Ketoconazole', 'Micafungin', 
        'Miconazole', 'Naftifine', 'Nystatin', 'Pimaricin', 'Posaconazole', 'Terbinafine', 'Terconazole'
    ]

    # Normalize both lists to lowercase for comparison
    compounds_lower = [compound.lower() for compound in kiewm_df['Compound Name'].tolist()]
    search_compounds_lower = [compound.lower() for compound in search_compounds]

    # Count how many of the search compounds are in the list
    count_found = [compound for compound in search_compounds_lower if compound in compounds_lower]

    # Output the result
    print(f"Found {count_found} of the compounds in the list.")
    
    
    new_filtered_data = min_max_scaling_column(new_filtered_data,'Local_Mi (bacteria: Score * Overlap)')
    new_filtered_data = min_max_scaling_column(new_filtered_data,'Local_Mi (search_times: Score * Overlap)' )
    # compounds = new_filtered_data['Comp
    # ound Name']
    # bacteria = new_filtered_data['Bacteria Name']
    # local_mi_scores = new_filtered_data['Local_Mi (bacteria: Score * Overlap)']
    
    
    # for compound, bacterium, score in zip(compounds, bacteria, local_mi_scores):
    #     G.add_node(compound, type='compound')
    #     G.add_node(bacterium, type='bacteria')
    #     G.add_edge(compound, bacterium, weight=score)

    # # Node colors based on type
    # node_colors = ['lightblue' if G.nodes[node]['type'] == 'compound' else 'lightgreen' for node in G.nodes]

    # # Edge labels (weights)
    # edge_labels = {(u, v): f"{d['weight']}" for u, v, d in G.edges(data=True)}

    # # Plot the graph
    # plt.figure(figsize=(12, 8))
    # pos = nx.spring_layout(G, seed=42)  # Layout for consistent positions

    # # Draw nodes, edges, and labels
    # nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=1500, edgecolors='black')
    # nx.draw_networkx_edges(G, pos, width=2, alpha=0.6)
    # nx.draw_networkx_labels(G, pos, font_size=10, font_color='black', font_weight='bold')

    # # Draw edge labels
    # nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8, label_pos=0.5)

    # # Add title and legend
    # plt.title("Connectivity Map: Compounds and Bacteria (Local_Mi Scores)", fontsize=14)
    # plt.axis('off')
    # plt.show()
    
    
    
    # fig = px.scatter(
    # new_filtered_data,
    # x='Compound Name',
    # y='Bacteria Name',
    # size='Local_Mi (bacteria: Score * Overlap)_scaled',  # Bubble size
    # color='Local_Mi (bacteria: Score * Overlap)_scaled',  # Bubble color
    # title="Connectivity Map for Compounds and Bacteria",
    # labels={"Score": "Score"},  # Color bar label
    # hover_data=['Local_Mi (search_times: Score * Overlap)'],
    # color_continuous_scale="Viridis"
    # )

    # fig.update_layout(
    #     xaxis=dict(tickangle=45),
    #     yaxis=dict(tickfont=dict(size=10)),
    #     title_x=0.5
    # )
    # fig.show()
    
if __name__=="__main__":
    main()
