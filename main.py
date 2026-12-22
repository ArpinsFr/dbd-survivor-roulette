from survivor_data.Survivors import Survivor
from random import randrange
import json
import os

DIR = os.path.dirname(__file__)

# Excludes common perks and disabled survivors (due to licencing reason)
EXCLUDED_SURVIVORS = ["common_perks.json", "laurie_strode.json"]

with open(os.path.join(DIR,'survivor_data/survivor_perks/common_perks.json')) as common_perks_json :
    common_perks = json.load(common_perks_json)

with open(os.path.join(DIR,'survivor_data/survivor_names.json')) as survivor_names_json :
    survivor_names = json.load(survivor_names_json)

def get_survivors():
    '''
    Returns list of all survivors id (not globaly disabled)
    () -> str list
    '''
    surv_list = os.listdir(os.path.join(DIR, "survivor_data/survivor_perks"))
    with open(os.path.join(DIR,'survivor_data/survivor_order.json')) as survivor_order_json :
        surv_list = json.load(survivor_order_json)['order']
        
    for excluded_surv in EXCLUDED_SURVIVORS :
        print(excluded_surv)
        print(excluded_surv[:-5])
        surv_list.remove(excluded_surv[:-5])

    return surv_list

def get_perks_dict():
    '''
    Return (perk_name : perk description) dictionnary
    () -> dict{str:str}
    '''
    perks_dict = common_perks.copy()
    survivors_dict = {}

    surv_list = os.listdir(os.path.join(DIR,"survivor_data/survivor_perks"))
    surv_list = [surv for surv in surv_list if surv not in EXCLUDED_SURVIVORS]

    for surv_path in surv_list :
        survivors_dict[surv_path[:-5]] = Survivor(os.path.join(DIR,'survivor_data/survivor_perks/'+surv_path))

    for surv in survivors_dict.values() :
        perks_dict = perks_dict | surv.perks

    return perks_dict

def randomize(survivor_flags={}) :
    '''Main function, generates a perk loadout based on enabled survivors (set in survivor_flags)'''

    # Common perks initialization
    perks_dict = common_perks.copy()
    
    # Unique perks initialization
    survivors_dict = {}
    surv_list = os.listdir(os.path.join(DIR,"survivor_data/survivor_perks"))
    surv_list = [surv for surv in surv_list if surv not in EXCLUDED_SURVIVORS]
    for surv_path in surv_list :
        survivors_dict[surv_path[:-5]] = Survivor(os.path.join(DIR,'survivor_data/survivor_perks/'+surv_path))

    # Unique perks choice
    for surv in survivor_flags.keys():
        survivors_dict[surv].active = survivor_flags[surv]
    for survivor in survivors_dict.values():
        if survivor.active :
            perks_dict = perks_dict | survivor.perks

    def draw():
        '''Main drawing function, uses values initialized in randomize()'''
        perks_list = list(perks_dict.keys())
        loadout = {}

        for i in range(4) :
            perk_number = randrange(0,len(perks_list))
            perk = perks_list[perk_number]
            loadout[perk] = perks_dict[perk]
            perks_list.pop(perk_number)

        return loadout

    return draw()
