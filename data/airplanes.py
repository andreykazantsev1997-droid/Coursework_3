import requests

def take_planes(coordinates_dict):
    """Функция для нахождения самолетов по координатам с источника"""
    params = {
        "lamin" : coordinates_dict["min_lat"],
        "lamax" : coordinates_dict["max_lat"],
        "lomin" : coordinates_dict["min_lon"],
        "lomax" : coordinates_dict["max_lon"]
    }
    response = requests.get(
        "https://opensky-network.org/api/states/all",
        params=params
    )
    data = response.json()
    if data and data.get("states") is not None:
        plane_list = data["states"]
        return plane_list
    return []