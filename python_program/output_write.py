import os
import re
# FOOD_PATTERN = r'\b(choclate(?:\s\w+)?|yogurt(?:\s\w+)?|fillet(?:\s\w+)?|pork(?:\s\w+)?|cow(?:\s\w+)?|fish(?:\s\w+)?|egg(?:\s\w+)?|wheat(?:\s\w+)?|vegetable(?:\s\w+)?|wine(?:\s\w+)?|milk(?:\s\w+)?)\b'
PATTERN = r'\bTOOLC:\d+\b|\bTAX_\d+\b|\bHGNC:\d+\b|\bBACG_\d+\b|\bTWFOOD_\d+\b|\bTWCELL_\d+\b|\bPATH_\d+\b|\bTWDIS_\d+\b'
INTERESTED_LIST = ["TAX_287", "TAX_303", "TAX_292", "TAX_294", "TAX_1423", "TAX_1402", "TAX_1390", "TAX_1351", "TAX_584", "TAX_1580",
                   "TAX_562", "TAX_1270", "TAX_5061", "TAX_5062", "TAX_5580", "TAX_1173061", "TAX_28572", "TAX_29917", "TAX_5537", "TAX_5476"]
def write_annotation(file_path, relations, annotations):
    header = ['Subject', 'Object', 'Subject Name',
              'Object Name', 'Score', 'Overlap']

    try:
        with open(file_path, 'w') as file:
            file.write("\t".join(header) + "\n")

            for rel in relations:
                if should_write_relation(rel) == True:
                    line = format_relation(rel, annotations)
                    file.write(line + "\n")
    except IOError as e:
        print(f"Error writing to file: {e}")


def should_write_relation(rel):
    """Determine if a relation should be written to the file."""
    if re.search(PATTERN, rel['subject'], re.IGNORECASE):
        return False
    elif rel['object'] in INTERESTED_LIST and (re.search(r'\bTAX_\d+\b',rel['object'],re.IGNORECASE)):
        print(rel['object'])
        return True
    # elif :
    #     return True
    # elif rel['object'] in INTERESTED_LIST :
    #     return True
    elif rel['subject'] == 'TWMET_01239':
        return False
    elif rel['object'] == 'TWMET_01239':
        return False
    elif rel['subject'] == rel['object']:
        return False
    # elif:
    #     return False

    # return True

def format_relation(rel, annotations):
    """Format a relation for writing to the file."""
    try:
        return "\t".join([
            rel['subject'],
            rel['object'],
            annotations[rel['subject']]['name'][0],
            annotations[rel['object']]['name'][0],
            str(rel['score']),
            str(rel['overlap']),
        ])
    except KeyError as e:
        print(f"Missing key in annotations: {e}")
        return ""

def write_annottaion_2(file_path, relations, annotations):
    
    header = ['Subject', 'Object', 'Subject Name',
              'Object Name', 'Score', 'Overlap']

    try:
        with open(file_path, 'w') as file:
            file.write("\t".join(header) + "\n")

            for rel in relations:
                if should_write_relation2(rel) == True:
                    line = format_relation2(rel, annotations)
                    file.write(line + "\n")
    except IOError as e:
        print(f"Error writing to file: {e}")


def should_write_relation2(rel):
    """Determine if a relation should be written to the file."""
    if re.search(PATTERN, rel['from'], re.IGNORECASE):
        return False
    elif rel['to'] in INTERESTED_LIST and (re.search(r'\bTAX_\d+\b',rel['to'],re.IGNORECASE)):
        print(rel['to'])
        return True
    # elif :
    #     return True
    # elif rel['object'] in INTERESTED_LIST :
    #     return True
    elif rel['from'] == 'TWMET_01239':
        return False
    elif rel['to'] == 'TWMET_01239':
        return False
    elif rel['to'] == rel['to']:
        return False
    # elif:
    #     return False

    # return True

def format_relation2(rel, annotations):
    """Format a relation for writing to the file."""
    try:
        return "\t".join([
            rel['from'],
            rel['to'],
            annotations[rel['from']]['name'][0],
            annotations[rel['to']]['name'][0],
            str(rel['score']),
            str(rel['overlap']),
        ])
    except KeyError as e:
        print(f"Missing key in annotations: {e}")
        return ""


def writing_enrichment_results(file_path, values):
    file_exists = os.path.isfile(file_path)
    headers = "\t".join(['Id', 'P-value', 'Hits foreground', ' No Hits foreground',
                        'Hits background', ' No Hits background', 'Ratio', 'Enrichment Score', 'Targets'])
    with open(file_path, 'a') as file:
        if not file_exists:
            file.write(','.join(headers) + '\n')
        # values['id'], values['pval'], values['hitsfg'], values['nohitsfg'],values['hitsbg'],values['nohitsbg'],values['ratio'], values['enrichment'],values['targets']
        file.write(f"{values['id'], values['pval'], values['hitsfg'], values['nohitsfg'], values['hitsbg'],
                   values['nohitsbg'], values['ratio'], values['enrichment'], values['targets']}\n")

# def writing_relation
# def writing_concept(file_name, concept_annot):
