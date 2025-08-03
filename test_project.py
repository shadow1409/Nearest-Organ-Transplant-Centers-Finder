import pytest
from project import project  # Import the module containing the core functions


def test_calculate_distance_haversine():
    """
    Tests the calculate_distance_haversine() function with various cases:
    1. Same coordinates should yield 0 distance.
    2. NYC to London (approx. 5570 km)
    3. Delhi to Mumbai (approx. 1150 km)
    4. Antipodal points (~20015 km, roughly half the Earth's circumference)
    """
    assert project.calculate_distance_haversine(0, 0, 0, 0) == pytest.approx(0.0)

    d = project.calculate_distance_haversine(40.7128, -74.0060, 51.5074, -0.1278)
    assert d == pytest.approx(5570, rel=0.05)

    d = project.calculate_distance_haversine(28.6139, 77.2090, 19.0760, 72.8777)
    assert d == pytest.approx(1150, rel=0.05)

    d = project.calculate_distance_haversine(0, 0, 0, 180)
    assert d == pytest.approx(20015, rel=0.05)


def test_get_link():
    """
    Tests the get_link() function to verify proper construction of Google Maps URLs.
    """
    assert project.get_link(0, 0) == "https://www.google.com/maps/place/0.0,0.0"
    assert (
        project.get_link(40.7128, -74.0061)
        == "https://www.google.com/maps/place/40.7128,-74.0061"
    )
    assert (
        project.get_link(28.6139, 77.2089)
        == "https://www.google.com/maps/place/28.6139,77.2089"
    )


def test_format():
    """
    Tests the format() function that builds a string for displaying center info.
    Ensures that formatting is correct and the output matches expectations.
    """
    center1 = {
        "Center Name": "Nadig, Dash and Dhillon Transplant Center",
        "Phone": "+910712465483",
        "Organs": "Pancreas; Liver; Bone Marrow; Intestine",
        "Distance": 54.558,
        "Latitude": 27.2898,
        "Longitude": 81.1414,
    }
    expected1 = (
        "\nCenter Name: Nadig, Dash and Dhillon Transplant Center\n"
        "Phone Number: +910712465483\n"
        "Organs: Pancreas; Liver; Bone Marrow; Intestine\n"
        "Distance: 54.558 km\n"
        "Google Maps Link: https://www.google.com/maps/place/27.2898,81.1414"
    )
    assert project.format(center1) == expected1

    center2 = {
        "Center Name": "Kamdar LLC Transplant Center",
        "Phone": "+918985798705",
        "Organs": "Lung; Bone Marrow; Pancreas",
        "Distance": 66.1815,
        "Latitude": 27.2898,
        "Longitude": 81.3599,
    }
    expected2 = (
        "\nCenter Name: Kamdar LLC Transplant Center\n"
        "Phone Number: +918985798705\n"
        "Organs: Lung; Bone Marrow; Pancreas\n"
        "Distance: 66.1815 km\n"
        "Google Maps Link: https://www.google.com/maps/place/27.2898,81.3599"
    )
    assert project.format(center2) == expected2

    center3 = {
        "Center Name": "Nicholson-Hudson Transplant Center",
        "Phone": "+1-305-576-6961x22514",
        "Organs": "Pancreas; Bone Marrow; Kidney",
        "Distance": 70.7338,
        "Latitude": 27.4754,
        "Longitude": 80.9169,
    }
    expected3 = (
        "\nCenter Name: Nicholson-Hudson Transplant Center\n"
        "Phone Number: +1-305-576-6961x22514\n"
        "Organs: Pancreas; Bone Marrow; Kidney\n"
        "Distance: 70.7338 km\n"
        "Google Maps Link: https://www.google.com/maps/place/27.4754,80.9169"
    )
    assert project.format(center3) == expected3
