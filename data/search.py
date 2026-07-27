import requests
from data.airplanes import take_planes

def take_coordinates(country_name):
    """Функция для нахождения страны по координатам с источника"""
    params = {
        "q" : country_name,
        "format" : "json",
        "limit" : 1
    }
    headers = {"User-Agent" : "Coursework_3"}
    response = requests.get(
        "https://nominatim.openstreetmap.org/search",
        params=params,
        headers=headers)
    data = response.json()
    if not data:
        return None
    coordinates = data[0]["boundingbox"]
    return {"min_lat":float(coordinates[0]),
            "max_lat":float(coordinates[1]),
            "min_lon":float(coordinates[2]),
            "max_lon":float(coordinates[3])}

