from data.search import take_coordinates
from data.airplanes import take_planes
import time

countries = ["Belarus", "Norway", "Sweden", "Poland"]
all_planes = []
for country in countries:
    coordinates = take_coordinates(country)
    if coordinates is not None:
        planes = take_planes(coordinates)
        all_planes.extend(planes)
        time.sleep(1)

print(f"Всего самолетов: {len(all_planes)}")
print(all_planes)
