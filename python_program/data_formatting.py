"""
This module is used do the filteration
for getting the compounds.

"""

import os
import re
import pandas as pd
PATTERN = r'\bTOOLC:\d+\b|\bTAX_\d+\b|\bHGNC:\d+\b|\bBACG_\d+\b|\bTWFOOD_\d+\b|\bTWCELL_\d+\b|\bPATH_\d+\b|\bTWDIS_\d+\b'
INTERESTED_LIST = ["TAX_287", "TAX_303", "TAX_292", "TAX_294", "TAX_1423", "TAX_1402", "TAX_1390", "TAX_1351", "TAX_584", "TAX_1580",
                   "TAX_562", "TAX_1270", "TAX_5061", "TAX_5062", "TAX_5580", "TAX_1173061", "TAX_28572", "TAX_29917", "TAX_5537", "TAX_5476"]



def data_filteration(relations_with_bacteria, annotations, relations_search_terms):
    
    columns_name = ['CompoundID', 'Bacteria', 'Compound Name',
              'Bacteria Name', 'Local_Mi (search_times: Score * Overlap)', 'Local_Mi (bacteria: Score * Overlap)']
    data_rows = []
    for rel in relations_with_bacteria:
        if should_take_into_relation(rel) == True:
            rows = format_relation(
                rel, annotations, relations_search_terms)
            data_rows.append(rows)
            
    df = pd.DataFrame(data_rows, columns=columns_name)
    return df
        
        

# def write_annotation(file_path, relations_with_bacteria, annotations, relations_search_terms):
#     # 'NHits (with search terms)', 'Hits (with bacteria)',
#     header = ['CompoundID', 'Bacteria', 'Compound Name',
#               'Bacteria Name', 'Local_Mi (search_times: Score * Overlap)', 'Local_Mi (bacteria: Score * Overlap)']

#     try:
#         with open(file_path, 'w') as file:
#             file.write("\t".join(header) + "\n")

#             for rel in relations_with_bacteria:
#                 if should_take_into_relation(rel) == True:
#                     line = format_relation(
#                         rel, annotations, relations_search_terms)
#                     file.write(line + "\n")
#     except IOError as e:
#         print(f"Error writing to file: {e}")


def should_take_into_relation(rel):
    """Determine if a relation should be taken care into account."""
    
    if re.search(PATTERN, rel['subject'], re.IGNORECASE):
        return False
    elif rel['object'] in INTERESTED_LIST and (re.search(r'\bTAX_\d+\b', rel['object'], re.IGNORECASE)):
        return True
    elif rel['subject'] == 'TWMET_01239':
        return False
    elif rel['object'] == 'TWMET_01239':
        return False
    elif rel['subject'] == rel['object']:
        return False


def get_total_hits_search_terms(evidence_search_terms_compound, rel_sub):

    for evidence in evidence_search_terms_compound:
        if evidence['object_string'] == rel_sub:
            return evidence['total_hits']


def get_total_hits_compond_bacteria(evidence_compound_bacteria, rel_sub):

    for evidence in evidence_compound_bacteria:
        if evidence['subject_string'] == rel_sub:
            return evidence['total_hits']


def get_search_terms_compound_local_mi(relations_search_terms, rel_sub):
    for rels in relations_search_terms:
        if rels['object'] == rel_sub:
            return rels['local_mi']


def format_relation(rel, annotations, relations_search_terms):
    """Formatting a relation """
    try:
        return [
            rel['subject'],
            rel['object'],
            annotations[rel['subject']]['name'][0],
            annotations[rel['object']]['name'][0],
            str(get_search_terms_compound_local_mi(
                relations_search_terms, rel['subject'])),
            str(rel['local_mi']),
        ]
    except KeyError as e:
        print(f"Missing key in annotations: {e}")
        return ""
