from xml.etree.ElementTree import Element


import xml.etree.ElementTree as ET

import requests

import reflex as rx

name_code = rx.Var.create({'BFSTC': 'Belfast', 'LBURN': 'Lisburn', 'LURGN': 'Lurgan', 'PDOWN': 'Portadown', 'SLIGO': 'Sligo', 'NEWRY': 'Newry', 'COLNY': 'Collooney', 'BALNA': 'Ballina', 'BMOTE': 'Ballymote', 'DDALK': 'Dundalk', 'FXFRD': 'Foxford', 'BOYLE': 'Boyle', 'CKOSH': 'Carrick on Shannon', 'DRMOD': 'Dromod', 'CLBAR': 'Castlebar', 'MNLAJ': 'Manulla Junction', 'WPORT': 'Westport', 'BYHNS': 'Ballyhaunis', 'CSREA': 'Castlerea', 'LFORD': 'Longford', 'CLMRS': 'Claremorris', 'DGHDA': 'Drogheda', 'ETOWN': 'Edgeworthstown', 'LTOWN': 'Laytown', 'GSTON': 'Gormanston', 'RSCMN': 'Roscommon', 'BBRGN': 'Balbriggan', 'SKRES': 'Skerries', 'MLGAR': 'Mullingar', 'RLUSK': 'Rush and Lusk', 'DBATE': 'Donabate', 'MHIDE': 'Malahide', 'M3WAY': 'M3 Parkway', 'ATLNE': 'Athlone', 'DBYNE': 'Dunboyne', 'PMNCK': 'Portmarnock', 'ENFLD': 'Enfield', 'KCOCK': 'Kilcock', 'GRGRD': 'Clongriffin', 'SUTTN': 'Sutton', 'BYSDE': 'Bayside', 'HWTHJ': 'Howth Junction', 'HOWTH': 'Howth', 'KBRCK': 'Kilbarrack', 'HAFLD': 'Hansfield', 'CLSLA': 'Clonsilla', 'CNOCK': 'Castleknock', 'RAHNY': 'Raheny', 'HTOWN': 'Harmonstown', 'MYNTH': 'Maynooth', 'PHNPK': 'Navan Road Parkway', 'CMINE': 'Coolmine', 'ASHTN': 'Ashtown', 'PELTN': 'Pelletstown', 'LXCON': 'Leixlip (Confey)', 'KLSTR': 'Killester', 'BBRDG': 'Broombridge', 'LXLSA': 'Leixlip (Louisa Bridge)', 'DCDRA': 'Drumcondra', 'CTARF': 'Clontarf Road', 'CNLLY': 'Dublin Connolly', 'DCKLS': 'Docklands', 'TARA ': 'Tara Street', 'HSTON': 'Dublin Heuston', 'PERSE': 'Dublin Pearse', 'WLAWN': 'Woodlawn', 'GCDK ': 'Grand Canal Dock', 'CLARA': 'Clara', 'BSLOE': 'Ballinasloe', 'ADAMS': 'Adamstown', 'ADAMF': 'Adamstown', 'ADMTN': 'Adamstown', 'LDWNE': 'Lansdowne Road', 'KISHO': 'Kishoge', 'KISHF': 'Kishoge', 'KISHS': 'Kishoge', 'PWESF': 'Park West and Cherry Orchard', 'PWESS': 'PARK WEST', 'CHORC': 'Park West and Cherry Orchard', 'CLDKN': 'Clondalkin', 'CLONS': 'Clondalkin', 'CLONF': 'Clondalkin', 'SMONT': 'Sandymount', 'HZLCH': 'Hazelhatch', 'HAZEF': 'Hazelhatch', 'HAZES': 'Hazelhatch', 'ATMON': 'Attymon', 'SIDNY': 'Sydney Parade', 'BTSTN': 'Booterstown', 'BROCK': 'Blackrock', 'ATHRY': 'Athenry', 'SEAPT': 'Seapoint', 'SHILL': 'Salthill and Monkstown', 'DLERY': 'Dun Laoghaire', 'SCOVE': 'Sandycove', 'GLGRY': 'Glenageary', 'DLKEY': 'Dalkey', 'ORNMR': 'Oranmore', 'GALWY': 'Galway', 'TMORE': 'Tullamore', 'KILNY': 'Killiney', 'SALNS': 'Sallins', 'SKILL': 'Shankill', 'CRGHW': 'Craughwell', 'WBROK': 'Woodbrook', 'BRAY ': 'Bray', 'NBRGE': 'Newbridge', 'CURAH': 'Curragh', 'KDARE': 'Kildare', 'ARHAN': 'Ardrahan', 'PTRTN': 'Portarlington', 'MONVN': 'Monasterevin', 'GSTNS': 'Greystones', 'KCOOL': 'Kilcoole', 'GORT': 'Gort', 'PTLSE': 'Portlaoise', 'ATHY ': 'Athy', 'WLOW ': 'Wicklow', 'RCREA': 'Roscrea', 'CJRDN': 'Cloughjordan', 'RDRUM': 'Rathdrum', 'BBRHY': 'Ballybrophy', 'NNAGH': 'Nenagh', 'CRLOW': 'Carlow', 'ENNIS': 'Ennis', 'ARKLW': 'Arklow', 'TPMOR': 'Templemore', 'BHILL': 'Birdhill', 'SXMBR': 'Sixmilebridge', 'CCONL': 'Castleconnell', 'MNEBG': 'Muine Bheag', 'THRLS': 'Thurles', 'GOREY': 'Gorey', 'LMRCK': 'Limerick', 'KKNNY': 'Kilkenny', 'THTWN': 'Thomastown', 'ECRTY': 'Enniscorthy', 'LMRKJ': 'Limerick Junction', 'TIPRY': 'Tipperary', 'CAHIR': 'Cahir', 'CLMEL': 'Clonmel', 'CKOSR': 'Carrick on Suir', 'CVILL': 'Charleville', 'WXFRD': 'Wexford', 'CPILE': 'Campile', 'BCLAN': 'Ballycullane', 'RLSTD': 'Rosslare Strand', 'TRLEE': 'Tralee', 'WBDGE': 'Wellingtonbridge', 'WFORD': 'Waterford', 'RLEPT': 'Rosslare Europort', 'BRGTN': 'Bridgetown', 'FFORE': 'Farranfore', 'MLLOW': 'Mallow', 'BTEER': 'Banteer', 'RMORE': 'Rathmore', 'MLSRT': 'Millstreet', 'KLRNY': 'Killarney', 'MDLTN': 'Midleton', 'CGTWL': 'Carrigtwohill', 'GHANE': 'Glounthaune', 'LSLND': 'LittleIsland', 'CORK ': 'Cork', 'FOTA ': 'Fota', 'CGLOE': 'Carrigaloe', 'RBROK': 'Rushbrooke', 'COBH ': 'Cobh', 'CITYJ': 'City Junction', 'CENTJ': 'Central Junction', 'DUNMR': 'Dunmurray', 'MOIRA': 'Moira'})


class Station:
    def __init__(self, name, alias, lat, long, code, id):
        self.name = name.text
        self.alias = alias.text if alias != "None" else None
        self.lat = lat.text
        self.long = long.text
        self.code = code.text
        self.id = id.text

    def get_trains(self):
        trains = ET.fromstring(requests.get(f"http://api.irishrail.ie/realtime/realtime.asmx/getStationDataByCodeXML?StationCode={self.code}").content)

        train_data = extract_dict(trains)

        return train_data


class RailAPI:
    def __init__(self):
        self.stations = []
        self.get_stations()

    def get_stations(self, station_type = "A"):
        """Get a list of stations in Ireland. station_type can be A for All, M for Mainline, S for Suburban and D for DART"""
        stations_data = requests.get(f"https://api.irishrail.ie/realtime/realtime.asmx/getAllStationsXML_WithStationType?StationType={station_type}")

        stations = [Station(*station) for station in ET.fromstring(stations_data.content)]
        self.stations = stations

        return stations

    def search_stations_name(self, filter: str):
        stations = requests.get(f"http://api.irishrail.ie/realtime/realtime.asmx/getStationsFilterXML?StationText={filter}").content

        return stations

    def get_train_locations(self):
        trains = ET.fromstring(requests.get("https://api.irishrail.ie/realtime/realtime.asmx/getHaconTrainsXML").content)

        train_data = extract_dict(trains)

        return train_data

    def find_station_from_code(self, code):
        if self.stations:
            stations = self.stations
        else:
            stations_raw = requests.get(f"https://api.irishrail.ie/realtime/realtime.asmx/getAllStationsXML")
            stations: list[Station] = [Station(*station) for station in ET.fromstring(stations_raw.content)]

        station = [stat for stat in stations if str(stat.code) == str(code)]

        if len(station) > 0:
            return station[0]
        else:
            return stations[-1]

    def get_trains_origin(self, code):
        trains = ET.fromstring(requests.get(f"http://api.irishrail.ie/realtime/realtime.asmx/getStationDataByCodeXML?StationCode={code}").content)

        train_data = extract_dict(trains)

        try:
            return [train for train in train_data if train["Origin"] == name_code[code]]
        except KeyError:
            return [{"Origin": "None", "Destination": "None"}]

    def get_trains_dest(self, code):
        trains = ET.fromstring(requests.get(f"http://api.irishrail.ie/realtime/realtime.asmx/getStationDataByCodeXML?StationCode={code}").content)

        train_data = extract_dict(trains)

        try:
            return [train for train in train_data if train["Destination"] == name_code[code]]
        except KeyError:
            return [{"Origin": "None", "Destination": "None"}]

def extract_dict(tree: ET.Element):
    objs = [obj for obj in tree]

    objs_dict = {}
    objs_extracted = []

    for obj in objs:
        for i in range(len(obj)):
            objs_dict[obj[i].tag.partition("}")[2]] = obj[i].text
        objs_extracted.append(objs_dict)
        objs_dict = {}

    return objs_extracted
