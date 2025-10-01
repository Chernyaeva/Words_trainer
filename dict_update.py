from kivy.storage.jsonstore import JsonStore
import gspread
import json

verbs_store = JsonStore('verbs.json')
adverbs_store = JsonStore('adverbs.json')
nouns_store = JsonStore('nouns.json')
verbs_with_prepositions_store = JsonStore('verbs_with_prepositions.json')
adjectives_store = JsonStore('adjectives.json')

sa = gspread.service_account(filename="service_account.json")
sh = sa.open("Deutsch")
worksheet = sh.worksheet("Adjektive")



def update_dict_3_levels(worksheet, store):
    my_records = worksheet.get_all_records()
    my_gs_keys = []
    for record in my_records:
        if record["Translation"].lower() not in store.store_keys():
            store.put(record["Translation"].lower(),
                                              f1=record["f1"].lower(),
                                              f2=record["f2"].lower(),
                                              f3=record["f3"].lower(),
                                              mst_qnt=5)
        my_gs_keys.append(record['Translation'])
    for store_key in store.store_keys():  # delete deleted from gs elements from store
        if store_key not in my_gs_keys:
            store.delete(store_key)




def update_dict_1_level(worksheet, store):
    my_records = worksheet.get_all_records()
    my_gs_keys = []
    for record in my_records:                      # put new words from gs to store
        store.put(record["Translation"].lower(),
                        f1=record["word"].lower(),
                        mst_qnt=5
                  )
        my_gs_keys.append(record['Translation'])
    for store_key in store.store_keys():           # delete deleted from gs elements from store
        if store_key not in my_gs_keys:
            store.delete(store_key)










#
#
# update_dict_3_levels(sh.worksheet("Verben"), JsonStore('verbs.json'))
# print(verbs_store.store_keys())
# update_dict_1_level(sh.worksheet("Adverbs"), JsonStore('adverbs.json'))
# print(adverbs_store.store_keys())
# update_dict_3_levels(sh.worksheet("Nomen"), JsonStore('nouns.json'))
# print(nouns_store.store_keys())
# update_dict_3_levels(sh.worksheet("Verben_Praepositionen"), JsonStore('verbs_with_prepositions.json'))
# print(verbs_with_prepositions_store.store_keys())
# update_dict_1_level(sh.worksheet("Adjektive"), JsonStore('adjectives.json'))
# print(adjectives_store.store_keys())