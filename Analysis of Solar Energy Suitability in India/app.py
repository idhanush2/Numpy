import streamlit as st
import rasterio
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
from PIL import Image
from geopy.geocoders import Nominatim

# Function to load GeoTIFF locally
def load_geotiff(tiff_path="solar_suitability_map.tif"):
    """Loads the GeoTIFF dataset."""
    dataset = rasterio.open(tiff_path)
    return dataset

# Function to categorize suitability score
def categorize_suitability(score):
    """Categorizes the suitability score into labels."""
    if score < 0.5:
        return "This area is not suitable for solar installation."
    elif score < 0.65:
        return "This area is suitable for solar installation."
    elif score < 0.77:
        return "This area is highly favorable for solar installation."
    elif score < 0.80:
        return "This area is very well-suited for solar installation."
    else:
        return "This area is ideal for solar installation."


# Function to get suitability score from a point
def get_suitability_score(dataset, lon, lat):
    """Returns the suitability score for the given coordinates."""
    row, col = dataset.index(lon, lat)
    return dataset.read(1)[row, col]

# Function to display the .jpg image of the suitability map
def display_image(image_path="solar_suitability_map_with_boundaries.jpg"):
    """Displays the .jpg image."""
    img = Image.open(image_path)
    st.image(img, use_container_width=True, caption="Solar Suitability Map Overlay")

# Function to get coordinates from city name using geopy
def get_coordinates_from_city(city_name):
    """Returns the coordinates (longitude, latitude) of a city."""
    geolocator = Nominatim(user_agent="solar_suitability_app")
    location = geolocator.geocode(city_name)
    if location:
        return location.longitude, location.latitude
    else:
        return None, None

# Streamlit app layout
st.title("Solar Suitability Analysis")
st.markdown("""
This app visualizes solar suitability across regions, categorizing areas based on their suitability score for solar energy deployment. 
You can select coordinates or enter a city name to find out how suitable that location is for solar energy.
""")

# Load GeoTIFF dataset
dataset = load_geotiff()

# Define bounds from the GeoTIFF
bounds = dataset.bounds

# Display the map overlay (image.jpg) with increased size
display_image()

# Input for city name or coordinates
option = st.selectbox("Would you like to enter a city name or coordinates?", ["City Name", "Coordinates"])

if option == "City Name":
    city_name = st.text_input("Enter City Name")
    if city_name:
        lon, lat = get_coordinates_from_city(city_name)
        if lon is not None and lat is not None:
            st.write(f"Coordinates for {city_name}: Longitude = {lon}, Latitude = {lat}")
        else:
            st.write("City not found, please try another.")
else:
    lon = st.number_input("Enter Longitude", min_value=float(bounds.left), max_value=float(bounds.right), value=float(bounds.left))
    lat = st.number_input("Enter Latitude", min_value=float(bounds.bottom), max_value=float(bounds.top), value=float(bounds.bottom))

# Calculate and display suitability score
if st.button("Get Suitability Score"):
    if lon is not None and lat is not None:
        score = get_suitability_score(dataset, lon, lat)
        suitability_label = categorize_suitability(score)
        st.write(f"The suitability score at ({lon}, {lat}) is {score:.2f}.")
        st.write(f"This location is: {suitability_label}")
    else:
        st.write("Invalid coordinates or city name.")

