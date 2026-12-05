from sab import RailAPI

api = RailAPI()

print(api.get_stations()[0].get_trains())
