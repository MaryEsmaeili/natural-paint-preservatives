#!/bin/bash
python finding_compound.py 
python add_compound_properties_pubchem.py
python data_filteration.py
python sugar_list_scrap.py
python california_hazzard_comp_filteration.py
python antifungal_agent_finteration.py
python sugar_compound_filteration.py 
python finding_functional_group.py
python HuggingFace.py
python merge_data_with_hugging_face.py
python plot_data.py

