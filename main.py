from data.search import take_coordinates
from data.airplanes import take_planes
import time
from database.db_manager import DBManager

db = DBManager()
db.create_tables()
countries_in_db = db.get_countries()

countries = ["Belarus", "Norway", "Sweden", "Poland", "Latvia", "Germany", "Spain", "Italy", "Russia", "Belgium"]
all_planes = []
if not countries_in_db:
    for country in countries:
        coordinates = take_coordinates(country)
        if coordinates is not None:
            db.insert_country(country, coordinates)
            time.sleep(1)
    countries_in_db = db.get_countries()

for row in countries_in_db:
    country_id = row[0]
    coords_dict = {
        "min_lat": row[2],
        "max_lat": row[3],
        "min_lon": row[4],
        "max_lon": row[5]
    }
    planes = take_planes(coords_dict)
    for plane in planes:
        db.insert_airplane(country_id, plane)
    time.sleep(1)

print(db.get_countries_and_aeroplanes_count())
print(db.get_avg_speed())
print(db.get_aeroplanes_with_higher_speed())
print(db.get_aeroplanes_with_keyword('ACA'))