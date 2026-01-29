# Personalized Travel Planner (FDA)

## Problem Statement
This Functional Design Assignment (FDA) solves the problem of obtaining
location-based travel information using external APIs.

Given two city names, the application:
- Converts city names into geographic coordinates
- Fetches real-time weather information
- Calculates the geodesic (straight-line) distance between the cities

This allows users to quickly understand weather conditions and distances
between locations without manual searching.

---

## APIs Used
- **OpenCage Geocoding API** – Converts city names into latitude and longitude
- **OpenWeatherMap API** – Provides current weather information

---

## Installation

Install all required dependencies using:

```bash
pip install -r requirements.txt

---

## Enviroment Setup

Create a .env file using the provided template:
cp .env.example .env

---

## Add your API keys inside the .env file:

OPENCAGE_KEY=opencage_api_key
OPENWEATHER_KEY=penweather_api_key

---

## How to Run the Application

Run the program from the project root directory:

python -m travel_planner_fda.main

---

## Example Input

Enter first city: Islamabad
Enter second city: Murree

---

## Example Output

City Details:

Islamabad
  Coordinates  : Latitude 33.7369, Longitude 73.0629
  Temperature  : 8.5 °C
  Feels Like   : 8.5 °C
  Weather      : Overcast Clouds

Murree
  Coordinates  : Latitude 33.9056, Longitude 73.3927
  Temperature  : 11.2 °C
  Feels Like   : 9.1 °C
  Weather      : Overcast Clouds

Geodesic distance between Islamabad and Murree: 163.35 km

