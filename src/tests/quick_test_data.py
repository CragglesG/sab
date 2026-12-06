from sab import RailAPI, Station
import requests
import xml.etree.ElementTree as ET

api = RailAPI()

print(api.get_stations()[0].get_trains())

stations_raw = requests.get(f"https://api.irishrail.ie/realtime/realtime.asmx/getAllStationsXML")
stations = [Station(*station) for station in ET.fromstring(stations_raw.content)]
stations = {stat.code: stat.name for stat in stations}
print(stations)
