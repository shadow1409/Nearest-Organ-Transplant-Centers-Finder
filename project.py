from math import radians, sin, cos, sqrt, atan2
import requests
import csv

def main():
    """
    Main function to initiate the organ center locator.
    - Gets user's location (manually or via IP lookup)
    - Finds the 10 nearest centers using Haversine distance
    - Prints the information in a formatted way
    """
    Location = location()
    centers = closest_10(*Location)
    print("\nThe Closest 10 centers are: ")
    i = 1
    for center in centers:
        print(f"Center Number: {i}", format(center), end="\n\n")
        i += 1

def format(center):
    """
    Formats a center's information into a human-readable multi-line string.

    Args:
        center (dict): Dictionary containing center details.

    Returns:
        str: Formatted string including name, phone, organs, distance, and map link.
    """
    format = (
        f"\nCenter Name: {center['Center Name']}"
        f"\nPhone Number: {center['Phone']}"
        f"\nOrgans: {center['Organs']}"
        f"\nDistance: {center['Distance']} km"
        f"\nGoogle Maps Link: {get_link(center['Latitude'], center['Longitude'])}"
    )
    return format

def get_link(lat, long):
    """
    Generates a Google Maps URL based on latitude and longitude.

    Args:
        lat (float): Latitude coordinate.
        long (float): Longitude coordinate.

    Returns:
        str: Google Maps link to the location.
    """
    return f"https://www.google.com/maps/place/{float(lat)},{float(long)}"

def closest_10(lat, long):
    """
    Finds the 10 closest organ transplant centers to the given coordinates.

    Args:
        lat (float): Latitude of the reference point.
        long (float): Longitude of the reference point.

    Returns:
        list: A list of up to 10 closest centers, each as a dictionary.
    """
    top_10 = []

    with open("location.csv", "r") as file:
        centers = csv.DictReader(file)

        for center in centers:
            dist = calculate_distance_haversine(
                lat, long, float(center["Latitude"]), float(center["Longitude"])
            )

            row = {
                "Center Name": center["Center Name"],
                "Phone": center["Phone"],
                "Organs": center["Organs"],
                "Latitude": center["Latitude"],
                "Longitude": center["Longitude"],
                "Distance": dist,
            }

            if len(top_10) < 10:
                top_10.append(row)
                top_10.sort(key=lambda x: x["Distance"])
            else:
                if dist < top_10[-1]["Distance"]:
                    top_10[-1] = row
                    top_10.sort(key=lambda x: x["Distance"])

    return top_10

def location():
    """
    Asks the user whether to enter location manually or fetch via IP.
    Handles input validation and fallback in case of network failure.

    Returns:
        tuple: (latitude, longitude) in decimal degrees.
    """
    choice = (
        input("Would you like to enter Location Manually ? -(YES/NO) ").lower().strip()
    )
    while True:
        if choice in ["yes", "no"]:
            break
        else:
            choice = input("Please input Yes/No ")
    if choice == "no":
        location = get_ip_location()
        if "error" not in location:
            return (location["latitude"], location["longitude"])
        else:
            print("Due to network error, Enter location Manually ?")

    while True:
        try:
            latitude = float(input("Enter Latitude in decimal format: "))
        except ValueError:
            print("Enter in correct format. Example: 25.8832 ")
            continue
        if not -90 <= latitude <= 90:
            print("Latitude must be in range from [-90,+90]")
            continue
        break

    while True:
        try:
            longitude = float(input("Enter Longitude in decimal format: "))
        except ValueError:
            print("Enter in correct format. Example: 84.2183 ")
            continue
        if not -180 <= longitude <= 180:
            print("Longitude must be in range from [-180,+180]")
            continue
        break

    return latitude, longitude

def get_ip_location():
    """
    Fetch the current IP-based geolocation of the user using the ipinfo.io API.

    Returns:
        dict: A dictionary containing location data with keys:
            - 'ip': IP address
            - 'latitude': Latitude coordinate (float)
            - 'longitude': Longitude coordinate (float)
            - 'city': City name
            - 'region': Region/State name
            - 'country': Country code (ISO)
        or
        dict: A dictionary with an 'error' key if location retrieval fails.
    """
    try:
        response = requests.get("https://ipinfo.io/json", timeout=5)
        response.raise_for_status()
        data = response.json()

        if "loc" in data:
            lat, lon = map(float, data["loc"].split(","))
            location = {
                "ip": data.get("ip"),
                "latitude": lat,
                "longitude": lon,
                "city": data.get("city"),
                "region": data.get("region"),
                "country": data.get("country"),
            }
            return location
        else:
            return {"error": "Location data not found."}

    except requests.RequestException as e:
        return {"error": str(e)}

def calculate_distance_haversine(lat_point1, lon_point1, lat_point2, lon_point2):
    """
    Calculate the great-circle distance between two points on Earth using the Haversine formula.

    Parameters:
        lat_point1 (float): Latitude of the first point in decimal degrees.
        lon_point1 (float): Longitude of the first point in decimal degrees.
        lat_point2 (float): Latitude of the second point in decimal degrees.
        lon_point2 (float): Longitude of the second point in decimal degrees.

    Returns:
        float: Distance between the two points in kilometers.
    """
    EARTH_RADIUS_KM = 6371.0

    lat1_rad, lon1_rad = radians(lat_point1), radians(lon_point1)
    lat2_rad, lon2_rad = radians(lat_point2), radians(lon_point2)

    delta_lat = lat2_rad - lat1_rad
    delta_lon = lon2_rad - lon1_rad

    a = (
        sin(delta_lat / 2) ** 2
        + cos(lat1_rad) * cos(lat2_rad) * sin(delta_lon / 2) ** 2
    )
    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    distance_km = EARTH_RADIUS_KM * c
    return round(distance_km, 4)

if __name__ == "__main__":
    main()
