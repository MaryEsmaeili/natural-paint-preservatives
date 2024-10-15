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
    
    
    interested_list = ["TAX_287", "TAX_303", "TAX_292", "TAX_294", "TAX_1423", "TAX_1402", "TAX_1390", "TAX_1351", "TAX_584", "TAX_1580",
                   "TAX_562", "TAX_1270", "TAX_5061", "TAX_5062", "TAX_5580", "TAX_1173061", "TAX_28572", "TAX_29917", "TAX_5537", "TAX_5476"]
    
    added_concept_id =['ANTIM_0001', 'ANTIM_0002', 'ANTIM_0003', 'ANTIM_0004', 'ANTIM_0005', 'ANTIM_0006', 'ANTIM_0007', 'ANTIM_0008', 'ANTIM_0009']
    
    new_search_word = ["antimicrobic", "anti-microbial", "antibiotic", "microbicidal", "biocidal", "fungicidal agent", "antimicrobial agents", "antimicrobial compounds", "natural antimicrobials", "antifungal agents"]
    keyword_2_pmids = []
    for word in new_search_word:
        keyword_2_pmids.extend(get_refset_free_search_pmids(session,url,api_key,word))
    
    # print(len(set(keyword_2_pmids)))
    keyword_2_pmids = list(set(keyword_2_pmids))

    keyword_2_pmids = list(keyword_2_pmids)
    concept_ids = set()
    chunk_size = 52
    for i in range(0, len(keyword_2_pmids), chunk_size):
        chunk_data = keyword_2_pmids[i:i + chunk_size]
        pmids_2_concepts = get_refset_concepts(session, url, api_key,chunk_data)
        concept_ids.update(sum(pmids_2_concepts, []))

    # Added the concept ids with the newly added concept id from the database
    concept_ids.update(added_concept_id)
    # PATTERN = ['TOOLC:', '^TAX_', ' ^HGNC:' , '^BACG_', '^TWFOOD_', '^TWCELL_',  '^PATH_',  '^TWDIS_']
    # PATTERN = r'\bTOOLC:'| 'TAX_\d+' | 'HGNC:_\d+' | 'BACG_'| 'TWFOOD_'| 'TWCELL_'| 'PATH_' | 'TWDIS_\b'
    PATTERN = r'\bTOOLC:\d+\b|\bTAX_\d+\b|\bHGNC:\d+\b|\bBACG_\d+\b|\bTWFOOD_\d+\b|\bTWCELL_\d+\b|\bPATH_\d+\b|\bTWDIS_\d+\b|\bTWRWO_\d+\b'
    remove_set = set()
    remove_set = {id for id in concept_ids if re.search(PATTERN, id)}



    # for id in concept_ids:
    #     for pat in PATTERN:
    #         match = re.search(pat, id)
    #         if match:
    #            remove_set.add(id)
    # print(len(remove_set))
    # print(remove_set)
    # print(concept_ids)
    filtered_set = concept_ids - remove_set
    print(len(filtered_set))
    # with open('new_id.txt','w') as file:
    #     file.write(",\n".join(filtered_set))
    # print(concept_ids)
    
    concepset_relation_list = []
    for concept_l in list(filtered_set): 
        # print(concept_l)
        # break
        concepset_relation_list.extend(get_conceptset_relation(session,url, payload, concept_l, interested_list))
    
    print(len(concepset_relation_list))
    for i in concepset_relation_list:
        with open('concept_relation.txt','w') as file:
            file.write(str(i))
        
    # print(concept_ids)
    # conceptset_rel = get_conceptset_relation(session,url, payload, filtered_set, interested_list)
    concepset_relation_list = sorted(concepset_relation_list, key=lambda k: k['score'], reverse=True)
    object_ids = {x['object']: 1 for x in concepset_relation_list}
    ids = list(concept_ids) + list(object_ids.keys())
    my_annot_list1 = get_annotation(session, url, payload, ids)
    write_annotation('data/annot_relation_result_concepset_relation.csv',  concepset_relation_list, my_annot_list1)
    
    
    #with-concept relation Api:
    my_rel_list = []
    for concept in filtered_set: 
        my_rel_list.append(get_relation(session,url,payload, concept))
    j = []
    for i in my_rel_list:
        for k in i:
            j.append(i[k])
    my_rel_list = sorted(j, key=lambda k: k['score'], reverse=True)
    object_ids = {x['to']: 1 for x in my_rel_list}
    ids = list(concept_ids) + list(object_ids.keys())
    my_annot_list = get_annotation(session, url, payload, ids)
    write_annottaion_2('data/annot_relation_result_concept_relation.csv',  my_rel_list, my_annot_list)
    

    
    
    
    
    
    
    
    
    #Ignore this for now:
    # evidence = get_evidence(session,url,payload,object_ids,interested_list)
    # with open('evidence.csv','w')as file:
    #     file.write(",".join(evidence))
    
    # enrichment = post_enrichment(session, url, payload, concept_ids, interested_list)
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
    # with open('significat.txt','w') as file:
    #     my_annot_list = get_annotation(session, url, payload, significant_ids)
    #     header = ['Concept ID','Name']
    #     file.write("\t".join(header) + "\n")
    #     for ids in significant_ids:
    #      line = [ids,my_annot_list[ids]['name'][0]]
    #      file.write(f"{line} \n")
    