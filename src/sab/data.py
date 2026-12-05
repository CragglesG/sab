import xml.etree.ElementTree as ET

import requests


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
        pass

    def get_stations(self, station_type = "A"):
        """Get a list of stations in Ireland. station_type can be A for All, M for Mainline, S for Suburban and D for DART"""
        stations_data = requests.get(f"https://api.irishrail.ie/realtime/realtime.asmx/getAllStationsXML_WithStationType?StationType={station_type}")

        stations = [Station(*station) for station in ET.fromstring(stations_data.content)]

        return stations

    def search_stations_name(self, filter: str):
        stations = requests.get(f"http://api.irishrail.ie/realtime/realtime.asmx/getStationsFilterXML?StationText={filter}").content

        return stations

    def get_train_locations(self):
        trains = ET.fromstring(requests.get("https://api.irishrail.ie/realtime/realtime.asmx/getHaconTrainsXML").content)

        train_data = extract_dict(trains)

        return train_data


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
