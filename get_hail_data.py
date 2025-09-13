import requests
import json

def get_hail_polygons():
    """
    Retrieves 1-day hail polygons from the NOAA SPC ArcGIS server.
    """
    url = "https://mapservices.weather.noaa.gov/vector/rest/services/outlooks/SPC_wx_outlks/MapServer/5/query"
    params = {
        "where": "1=1",
        "outFields": "*",
        "f": "geoJSON"
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)

        data = response.json()

        # Pretty print the JSON response
        print(json.dumps(data, indent=2))

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    get_hail_polygons()
