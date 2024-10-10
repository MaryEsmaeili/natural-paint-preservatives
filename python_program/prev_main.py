from api_call_functions import *
from output_write import *
import json
from session import *
import pandas as pd

def get_json(file_name):

    with open(file_name) as file:
        file_data = json.load(file)
    return file_data


if __name__ == '__main__':

    app_json = get_json('application.json')

    api_key = app_json['api_key']
    url = app_json['base_url']
    refer_url = app_json['refer_url']
    concepts_str = app_json['concepts_str']
    concept_ids = app_json['ids']
    file_path = app_json['output_file_path']

    session, payload = session_start(api_key, url, refer_url)

    # relation = get_relation(session, url, payload, concepts_str)

    # object_ids = {x['object']: 1 for x in relation}
    # ids = concept_ids + list(object_ids.keys())

    # annotation = get_annotation(session, url, payload, ids)

    # gram_negative_bac = [
    # "Alcaligenes spp.",
    # "Citrobacter freundii",
    # "Escherichia coli",
    # "Proteus mirabilis",
    # "Proteus vulgaris",
    # "Pseudomonas aeruginosa",
    # "Pseudomonas fluorescens",
    # "Pseudomonas putida"
    # ]
    # for bac in gram_negative_bac:
    #     print(bac)
    #     search_result = search(session, url, api_key, bac)
    #     print(search_result)
    # search(session, url, api_key, "antibacterial")
    synonyms = ['antimicrobic', 'antibacterial', 'antifungal', 'anti-microbial', 'antibiotic',
                'bactericidal', 'bacteriostatic', 'microbicidal', 'biocide', 'biocidal',
                'fungicidal agent', 'desinfection']

    # for syno in synonyms:
    #     print(syno)
    #     search_result = search(session, url, api_key, syno)
    #     print(search_result)

    # pmids = [38833191, 38832787, 38832774, 38832773, 38832766, 38832716, 38832539, 38832335, 38832306, 38832117, 38832112, 38831886,
    #          38831324, 38831167, 38831030, 38830808, 38830804, 38830797, 38830319, 38828395, 38828377, 38828360, 38828175, 38828162,
    #          38828046, 38828022, 38827516, 38827340, 38827157, 38827151, 38827133, 38827021, 38826744, 38826609, 38826521, 38825655, 38824388
    # #          ]

    pmids = ["38833191", "38832787", "38832774", "38832773", "38832766", "38832716", "38832539",
             "38832335", "38832306", "38832117", "38832112", "38831886", "38831324", "38831167", "38831030", "38830808", "38830804", "38830797",
             "38830319", "38828395", "38828377", "38828360", "38828175", "38828162", "38828046", "38828022", "38827516", "38827340", "38827157",
             "38827151", "38827133", "38827021", "38826744", "38826609", "38826521", "38825655", "38824388"]
    # concept_ids = set()
    # for id in pmids:
    #     pmids_2_concepts = get_refset_concepts(session, url, api_key, id)
    #     # print(sum(pmids_2_concepts,[]))
    #     # val = [values for key, values in pmids_2_concepts.items()]
    #     concept_ids.update(sum(pmids_2_concepts, []))
    # print(len(concept_ids))
    # print(concept_ids)

    # for c_id in concept_ids:
    # enrichment_result = post_enrichment(session,url, payload,concept_ids)
    # # print(len(enrichment_result))
    # for key, values in enrichment_result.items():

    #     # print(values['id'])
    #     # print(type(values['id']))
    #     pval  = float(values['pval'])
    #     print(pval)
    #     if pval < 0.05:
    #         print('hello')
    #         writing_enrichment_results('enrichment_result.csv', values)
    # # break

interested_list = ["TAX_287", "TAX_303", "TAX_292", "TAX_294", "TAX_1423", "TAX_1402", "TAX_1390", "TAX_1351", "TAX_584", "TAX_1580",
                   "TAX_562", "TAX_1270", "TAX_5061", "TAX_5062", "TAX_5580", "TAX_1173061", "TAX_28572", "TAX_29917", "TAX_5537", "TAX_5476"]

tenwise_concept_ids = [
    "TAX_287", "TAX_303", "TAX_292", "TAX_294", "TAX_1423", "TAX_1402",
    "TAX_1390", "TAX_1351", "TAX_584", "TAX_1580", "TAX_562", "TAX_1270",
    "TAX_5061", "TAX_5062", "TAX_5580", "TAX_1173061", "TAX_28572",
    "TAX_29917", "TAX_5537", "TAX_5476"]

# print(f"Different from Jasper{set(tenwise_concept_ids).intersection(set(interested_list))}")
# print(concept_ids.intersection(set(interested_list)))

# rel = get_relation(session, url, payload, interested_list)
# my_rel_list = sorted(rel, key=lambda k: k['overlap'], reverse=True)
# object_ids = {x['object']: 1 for x in my_rel_list}
# ids = list(concept_ids) + list(object_ids.keys())
# # print(len(ids))
# my_annot_list = get_annotation(session, url, payload, ids)
search_item =['ANTIM_0001', 'ANTIM_0002', 'ANTIM_0003', 'ANTIM_0004', 'ANTIM_0005', 'ANTIM_0006', 'ANTIM_0007', 'ANTIM_0008', 'ANTIM_0009']
name_list = [
    "antimicrobial",
    "biocide",
    "paint",
    "preservative",
    "antifungal",
    "antibacterial",
    "bacteriostatic",
    "bactericidal",
    "fungicidal"
]
# for item in name_list:
    
#     search_concept = get_concept_search(session, url, api_key, item)
    # print(search_concept)
# writing_anotation('result.csv', my_annot_list, my_rel_list)
# print(get_annotation(session, url, payload, search_item))

# j = 0
# print(my_rel_list)
# for rel in my_rel_list:
#     print(my_annot_list[rel['subject']]['name'][0])
# conceptset_rel = get_ceonceptset_relation(session,url, payload, concept_ids, interested_list)

# j =0
# for i in conceptset_rel:
#     j+=1
#     print(i)
#     if j == 50:
#         break
# print(conceptset_rel)
# my_rel_list = sorted(conceptset_rel, key=lambda k: k['score'], reverse=True)
# print(f'Max: Overlap: {max(conceptset_rel['overlap'])}, min overlap: {min(conceptset_rel['overlap'])}')
# object_ids = {x['object']: 1 for x in my_rel_list}
# ids = list(concept_ids) + list(object_ids.keys())
# # print(len(ids))
# my_annot_list = get_annotation(session, url, payload, ids)
# writing_anotation('result2.csv',  my_rel_list, annotation=my_annot_list)

# concept_annot = get_annotation(session, url, payload,concept_ids)
# with open('concept_name.csv')


# print(get_annotation(session, url, payload, 'TWMET_01239'))

search_keywords = [
    'antimicrobic', 'antibacterial', 'antifungal', 'anti-microbial', 'antibiotic',
    'bactericidal', 'bacteriostatic', 'microbicidal', 'biocide', 'biocidal',
    'fungicidal agent', 'desinfection', 'antimicrobial agents', 'antimicrobial compounds',
    'natural antimicrobials', 'food preservatives', 'antifungal agents',
    'cosmetic preservatives', 'pharmaceutical preservatives'
]
new_search_word = ["antimicrobic", "anti-microbial", "antibiotic", "microbicidal", "biocidal", "fungicidal agent", "desinfection", "antimicrobial agents", "antimicrobial compounds", "natural antimicrobials", "food preservatives", "antifungal agents", "cosmetic preservatives", "pharmaceutical preservatives"]


query = " OR ".join(f'"{term}"' for term in new_search_word)
print(query)

keyword_2_pmids = []
# for words in search_keywords:
# print(get_concept_search(session,url,api_key,search_keywords))
for word in search_keywords:
    keyword_2_pmids.extend(get_refset_free_search_pmids(session,url,api_key,word))

# keyword_2_pmids_2= get_refset_free_search_pmids(session,url,api_key,query)
# print(keyword_2_pmids)
# print(len(keyword_2_pmids))
# keyword_2_pmids = set(keyword_2_pmids)
# print(len(keyword_2_pmids))
# print(len(keyword_2_pmids_2))
print(list(keyword_2_pmids))
concept_ids = set()
# for id in pmids:
# for id in list(keyword_2_pmids):
keyword_2_pmids = list(keyword_2_pmids)
pmids_2_concepts_1 = get_refset_concepts(session, url, api_key,keyword_2_pmids[:len(keyword_2_pmids)/2])
concept_ids.update(sum(pmids_2_concepts_1, []))
pmids_2_concepts_2 = get_refset_concepts(session, url, api_key,keyword_2_pmids[len(keyword_2_pmids)/2:])
concept_ids.update(sum(pmids_2_concepts_2, []))

with open('concept_id_new_search_word2.txt', 'w') as file:
    for id in concept_ids:
        file.write(f'{id}\n')

cd1_df = pd.read_csv('concept_id_freee_search.txt', header=None)
cd2_df = pd.read_csv('concept_id_new_search_word.txt', header=None)
# df= cd1_df.merge(cd2_df, left_index=True, right_index=True)


# print(cd1_df.iloc[:,0].to_list())
# print(len(cd1_df.iloc[:,0].to_list()))
# l1 = set(cd1_df.iloc[:,0].to_list())
# print(len(l1))
# l2 = set(cd2_df.iloc[:,0].to_list())
# print(l2)
# print(l1)
# print(l1.intersection(l2))
# print(len(l1.intersection(l2)))
# print(l2.intersection(l1))
# print(len(l2.intersection(l1)))
# print(len(set(df.iloc[:,0].to_list()).intersection(set(df.iloc[:,1].to_list()))))
# print(len(concept_ids))

# enrichment = post_enrichment(session, url, payload, concept_ids)
# # print(enrichment)
# significant_ids = set()
# for key, values in enrichment.items():
#     pval  = float(values['pval'])
#     print(pval)
#     if pval < 0.05 and values['hitsfg'] >10 and values['enrichment'] > 10 :
#         # if (values['id'] in interested_list ) or  (values['targets'] in interested_list ): 
#         # if (values['id'] in interested_list) or any(target in interested_list for target in values['targets']):
#         if any(target in interested_list for target in values['targets']):
#         # print(values['targets'])
#             significant_ids.add(values['id'])
#             for val in values['targets']:
#                 significant_ids.add(val)
#             writing_enrichment_results('enrichment_result2.csv', values)

# print(significant_ids)
# print(len(significant_ids))

# conceptset_rel = get_ceonceptset_relation(session,url, payload, concept_ids, interested_list)

# my_rel_list = sorted(conceptset_rel, key=lambda k: k['score'], reverse=True)
# object_ids = {x['object']: 1 for x in my_rel_list}
# ids = list(concept_ids) + list(object_ids.keys())
# my_annot_list = get_annotation(session, url, payload, ids)

# # annot_significant_id = get_annotation(session, url, payload, significant_ids)
# evidence = get_evidence(session, url, payload, concept_ids,interested_list)
# writing_anotation('annot_relation_result.csv',  my_rel_list, annotation=my_annot_list)
# print(evidence)

