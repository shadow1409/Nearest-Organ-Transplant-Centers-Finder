# 🏥 Nearest Organ Transplant Centers Finder

## Description: 
This Python project is a simple command-line tool that allows users to find
the 10 closest organ transplant centers based on either their current location
(using IP geolocation) or a manually entered latitude and longitude.

The tool calculates distances using the Haversine formula and provides Google
Maps links for each center. The data is stored in a `location.csv` file.

---

## 📚 Table of Contents

* [📂 File Structure](#-file-structure)
* [📦 Features](#-features)
* [⚠️ Disclaimers](#️-disclaimers)

  * [🔎 IP-Based Location Accuracy](#-ip-based-location-accuracy)
  * [⚠️ Dataset Disclaimer](#️-dataset-disclaimer)
* [🛠️ Requirements](#️-requirements)
* [📄 Usage](#-usage)
* [🔍 Function Explanations](#-function-explanations)
* [📊 CSV File Structure](#-csv-file-structure)
* [📜 License](#-license)
* [🙋‍♂️ Author](#️-author)
* [💡 Suggestions & Future Ideas](#-suggestions--future-ideas)

---

## 📂 File Structure

```
.
├── location.csv              # Dataset with organ center data (name, coords, etc.)
├── main.py                   # Main application logic
├── requirements.txt          # Python dependency list
└── README.md                 # Documentation file (this one)
```

---

## 🚀 Features

* 🌐 Auto-detects your location using IP geolocation (`ipinfo.io`)
* ✍️ Optionally lets you manually enter your coordinates
* 🧮 Calculates and sorts distances using the Haversine formula
* 📍 Displays the 10 closest transplant centers
* 📞 Shows name, contact number, available organs, and a Google Maps link

---

## ⚠️ Disclaimers

### 🔎 IP-Based Location Accuracy

IP geolocation is not always precise. It may show the location of your service
provider or a nearby node, rather than your actual physical address. For best
results, manually enter your location.

### ⚠️ Dataset Disclaimer

The dataset used in `location.csv` is fictional and included only for testing
and demonstration purposes. Do not rely on it for real-world medical queries.

---

## 🛠️ Requirements

You’ll need Python 3.6 or higher to run this project.

### 📦 Python Packages

Install the only required package:

```
pip install -r requirements.txt
```

Contents of `requirements.txt`:

```
requests
```

#### 🧰 Why `requests`?

This project uses the `requests` library to send an HTTP request to the
`ipinfo.io` service in order to fetch your public IP-based location. It handles:

* HTTP requests and responses
* JSON parsing
* Error status checking

Official docs: [https://docs.python-requests.org/](https://docs.python-requests.org/)

---

## 📄 Usage

1. Ensure `location.csv` is in the same directory and contains this header:

   ```csv
   Center Name,Phone,Organs,Latitude,Longitude
   ```

2. Run the main script:

   ```bash
   python project.py
   ```

3. Choose how to provide your location when prompted:

   * Enter `YES` to input your coordinates manually
   * Enter `NO` to detect location via IP

4. View the list of 10 nearest transplant centers with their:

   * Name
   * Phone number
   * Organs available
   * Distance in kilometers
   * Google Maps link

---

## 🔍 Function Explanations

---

### `main()`

This is the central driver of the application. When you execute `main.py`, the
`main()` function is the entry point. It begins by calling the `location()`
function, which determines the user’s current geographical location—either
manually entered or auto-detected via IP.

Once the coordinates are available, it passes them to the `closest_10()`
function. This retrieves a list of the 10 nearest organ transplant centers
based on distance calculations using the Haversine formula.

The results returned by `closest_10()` are stored in a list. Then, the `main()`
function iterates through each item in this list and formats the output
using the `format()` function. This provides clean and readable output for
users in the terminal.

It ensures the program flows smoothly, coordinating all other sub-functions
in a logical order. The function is simple, clear, and acts like a traffic
controller directing input, processing, and output.

---

### `format(center)`

This function is responsible for turning a dictionary containing organ center
information into a well-formatted multi-line string that can be printed on
the screen.

It expects a `center` dictionary with keys like:

* `name`: The center’s name
* `phone`: Contact number
* `organs`: Organs available for transplant
* `lat`: Latitude coordinate
* `long`: Longitude coordinate
* `distance`: Distance from the user

It builds a readable format, something like:

```
🏥 Center Name
📞 Phone: xxx
🧠 Organs: Kidney, Liver
📍 Distance: 23.1 km
🌍 Maps: <Google Maps Link>
```

The function also calls `get_link(lat, long)` internally to create the
Google Maps URL based on the coordinates. This output string is returned
to the calling function (`main()`), which prints it on the terminal.

---

### `get_link(lat, long)`

A utility function that accepts latitude and longitude values and returns a
Google Maps link pointing to that exact location.

It constructs the URL as follows:

```
https://www.google.com/maps/place/{latitude},{longitude}
```

No API key or additional library is needed. This simple URL can be pasted
directly into a browser or clicked in some terminals, opening Google Maps
with the specified coordinates.

This enhances the user experience by allowing quick visual identification of
the transplant center's position.

---

### `closest_10(lat, long)`

This function is at the core of the application’s logic. It takes the user’s
latitude and longitude as input and compares it against all entries in the
`location.csv` file to determine the 10 nearest organ transplant centers.

Here’s how it works:

1. Opens the CSV file using Python's built-in CSV module.
2. Skips the header row.
3. Reads each row, extracting the name, phone number, organs, and coordinates.
4. Converts latitude and longitude fields to floating-point numbers.
5. Calls `calculate_distance_haversine()` to compute distance from the user.
6. Builds a dictionary for each center with relevant info.

To maintain only the 10 nearest centers:

* A list is maintained.
* If fewer than 10 entries exist, items are added directly.
* If 10 items already exist, the farthest one is replaced if a closer one is found.

The final list of 10 is sorted by distance and returned to the caller.
This function enables scalable comparisons—even with hundreds of centers.

---

### `location()`

This function handles user input and decides whether the user’s location will
be manually entered or automatically detected through IP geolocation.

It begins by asking:

```
Do you want to enter your location manually? (YES/NO):
```

* If the user enters `NO`, it calls the `get_ip_location()` function.
* If `YES`, it prompts the user to enter latitude and longitude values.

Manual entries are validated to ensure:

* Latitude is between -90 and 90
* Longitude is between -180 and 180
* Inputs are convertible to floats

If any input is invalid, the user is prompted again. Once valid coordinates
are received—either from IP or manual entry—the function returns a tuple:

```python
(latitude, longitude)
```

This centralizes all location-related input and handles fallback gracefully.

---

### `get_ip_location()`

This function uses a free public API (`ipinfo.io`) to fetch the user's
approximate geographical location via their public IP address.

Steps:

1. Makes a GET request to `https://ipinfo.io/json`
2. Parses the returned JSON data
3. Extracts the `loc` field, which contains a string in the format `lat,long`
4. Splits this string into separate float values
5. Returns them as a tuple `(lat, long)`

If anything goes wrong—no internet, bad JSON, etc.—the function returns a
dictionary with an error flag: `{"error": True}`.

The calling function (`location()`) checks for this and handles it
appropriately by falling back to manual input.

This gives users a quick-start option, making the tool more friendly.

---

### `calculate_distance_haversine(lat1, lon1, lat2, lon2)`

Implements the Haversine formula, a well-known algorithm for calculating the
shortest distance over the Earth’s surface (as the crow flies) between two
geographical points given their latitude and longitude.

Steps involved:

1. Converts all degree inputs to radians

2. Calculates delta values (differences in coordinates)

3. Applies the Haversine formula:

   ```
   a = sin²(Δlat/2) + cos(lat1) × cos(lat2) × sin²(Δlon/2)
   c = 2 × atan2(√a, √(1−a))
   d = R × c
   ```

   Where R = Earth's radius (6371 km)

4. The result is the distance in kilometers, which is rounded to 4 decimal
   places before being returned.

This function ensures that all distance calculations in the tool are
geographically accurate to within 0.5% for real-world distances under 1000 km.

---

## 📊 CSV File Structure

The organ transplant center data used by this project is stored in a CSV file
named `location.csv`. This file is essential for the application to function
correctly.

It must follow the structure below:

```csv
Center Name,Phone,Organs,Latitude,Longitude
Apollo Hospital,011-12345678,Kidney|Liver|Heart,28.5672,77.2100
Fortis Delhi,011-87654321,Heart|Liver,28.7041,77.1025
...
```

### ✅ Column Descriptions

* **Center Name**: Name of the medical transplant center
* **Phone**: Contact phone number (can include area code or STD code)
* **Organs**: A `|`-separated list of organs available for transplant
* **Latitude**: Latitude coordinate in decimal degrees (e.g. `28.7041`)
* **Longitude**: Longitude coordinate in decimal degrees (e.g. `77.1025`)

### ⚠️ Notes:

* Header row is mandatory and must not be deleted.
* Each organ is separated by a pipe `|`, not a comma.
* The file must be encoded in UTF-8 and saved with `.csv` extension.

### 🔧 Customization:

You can extend or replace this file with real datasets. Just ensure you
follow the same header structure and value types.

Feel free to add more rows for better testing. The `closest_10()` function
will dynamically adjust to more entries.

---

## 📜 License

This project is licensed under a **Custom Non-Commercial License**.  
See [LICENSE.md](https://github.com/shadow1409/Nearest-Organ-Transplant-Centers-Finder?tab=License-1-ov-file#-license) for full terms and commercial inquiries.


---

## 🙋‍♂️ Author

Crafted with passion by an aspiring engineer and developer.  
This project was built for educational and demonstration purposes —  
to practice Python, geolocation logic, and file handling.

You're welcome to fork it, extend it, and adapt it to your needs —  
as long as it's for **non-commercial use** (see license).

---

## 💡 Suggestions & Future Ideas

If you're interested, here are some enhancements you could explore:

- ✅ Add GitHub badges (build status, license, stars)
- 📦 Auto-install dependencies via a `requirements.txt`
- 📊 Use real, open datasets for transplant centers
- 🧭 Add interactive maps (e.g., Folium or Leaflet.js)
- 🖥️ Convert to a GUI app using Tkinter or PyQt
- 🌐 Turn into a Flask API or minimal web app

Feel free to reach out or submit suggestions via GitHub Issues.  
Happy coding! 🚀
