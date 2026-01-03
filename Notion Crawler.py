import requests, json
API_KEY = ""
headers = {"Authorization" : "Bearer " + API_KEY, 
           "Content-Type" : "application/json", 
           "Notion-Version" : "2025-09-03"}





### -------> LIBRARY Connection <------- ###
LIBRARY_ds = ""
LIBRARY_filter = {"filter": {"and": [
                    {"or": [{"property": "Year", "select": {"equals": "2025"}}, {"property": "Year", "select": {"equals": "2026"}}]},
                    {"property": "Month", "select": {"is_not_empty": True}}
                 ]}}
LIBRARY_propref = {'Name': {'type': 'str', 'path': ['properties', 'Name', 'title', 0, 'plain_text']},
                 'Cover': {'type': 'str', 'path': ['cover', 'external', 'url']},
                 'Date Started': {'type': 'str', 'path': ['properties', 'Date Started', 'date', 'start']},
                 'Month': {'type': 'str', 'path': ['properties', 'Month', 'select', 'name']},
                 'Year': {'type': 'str', 'path': ['properties', 'Year', 'select', 'name']},
                 'Cost': {'type': 'float', 'path': ['properties', 'Cost', 'number']},
                 'Rating': {'type': 'str', 'path': ['properties', 'Rating', 'select', 'name']},
                 'Minutes': {'type': 'int',  'path':['properties', 'Minutes', 'number']},
                 'Hours': {'type': 'str', 'path': ['properties', 'Hours', 'formula', 'string']},
                 'Pages per Minute': {'type': 'float', 'path': ['properties', 'Pages per Minute', 'formula', 'number']}
                 }



LIBRARYGOALS_ds = ""
LIBRARYGOALS_filter = {"filter": {"property": "Year", "select": {"equals": "2026"}}}
LIBRARYGOALS_propref = {'Total Read': {'type': 'int', 'path': ['properties', 'Total Read', 'rollup', 'number']},
                        'Goal': {'type': 'int', 'path': ['properties', 'Goal', 'number']},
                        'Hours': {'type': 'int', 'path': ['properties', 'Total Read', 'rollup', 'number']}
                        }


### -------> GAMING Connection <------- ###
GAMING_ds = ""
GAMING_filter = {}
GAMING_propref = {}


GAMINGSPEND_ds = ""
GAMINGSPEND_filter = {}
GAMINGSPEND_propref = {}


### -------> WATCH Connection <------- ###
WATCH_ds = ""
WATCH_filter = {}
WATCH_propref = {}


### -------> GALLERY Connection <------- ###
GALLERY_ds = ""
GALLERY_filter = {}
GALLERY_propref = {}





### -------> CONNECTIONS DICT BUILD <------- ###
CONNECTIONS = {
    'Library': {
        'Main': {'ID': LIBRARY_ds, 
                 'FILTER': LIBRARY_filter, 
                 'REF': LIBRARY_propref, 
                 'DATA': []},
        'Secondary': {'ID': LIBRARYGOALS_ds, 
                      'FILTER': LIBRARYGOALS_filter, 
                      'REF': LIBRARYGOALS_propref, 
                      'DATA': []}},
    'Gaming': {
        'Main': {'ID': GAMING_ds, 
                 'FILTER': GAMING_filter, 
                 'REF': GAMING_propref, 
                 'DATA': []},
        'Secondary': {'ID': GAMINGSPEND_ds, 
                      'FILTER': GAMINGSPEND_filter, 
                      'REF': GAMINGSPEND_propref, 
                      'DATA': []}},
    'Watch': {
        'Main': {'ID': WATCH_ds, 
                 'FILTER': WATCH_filter, 
                 'REF': WATCH_propref, 
                 'DATA': []}},
    'Gallery': {
        'Main': {'ID': GALLERY_ds, 
                 'FILTER': GALLERY_ds, 
                 'REF': GALLERY_propref, 
                 'DATA': []}
    }}










def emptyHandler(item, type):
    return item if item else "" if type == 'str' else 0

def rankCreator(propertyName, direction, newName):
    toRank = [(key, data) for key, data in DUMP.items()]
    try:
        toRank.sort(key=lambda x: x[1].get(propertyName, 0), reverse=direction)
        for rank, (key, data) in enumerate(toRank):
            DUMP[key][newName] = rank + 1
    except:
        pass

def databaseCleaner(DATASOURCE, res):
    for i, ITEM in enumerate(res['results']):
        DUMP[i] = {}
        for PROP, PROP_PATH in DATASOURCE['REF'].items():
            tempItem = ITEM
            try:
                for _ in PROP_PATH['path']:
                    tempItem = tempItem[_]
                    tempItem = emptyHandler(tempItem, PROP_PATH['type'])
                    DUMP[i][PROP] = tempItem
            except:
                pass
    
    rankCreator('Minutes', True, 'MinutesRanking')
    rankCreator('Date Started', True, 'DateRanking')
    rankCreator('Rating', True, 'StarRanking')

    for i, x in DUMP.items():
        if x.get('Hours'):
            x['DisplayText'] = f"{x['Hours']} | {x['Rating']}"
    
    return DUMP





for _, VIEW in CONNECTIONS.items():
    for __, DATASOURCE in VIEW.items():
        if DATASOURCE['REF']:  # -- These are open for extraction
            try:
                DUMP = {}
                res = requests.post(f'https://api.notion.com/v1/data_sources/{DATASOURCE["ID"]}/query', headers=headers, json=DATASOURCE["FILTER"]).json()
                dump = databaseCleaner(DATASOURCE, res)
                CONNECTIONS[_][__]['DATA'] = dump
            except Exception as e:
                print(e)





with open('Notion_Data.json', 'w') as fp:
    json.dump(CONNECTIONS, fp)
