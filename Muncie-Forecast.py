#Downloads and parses JSON data
import json
import ssl
from urllib.request import urlopen

def main():
    # First url; creates a url to get weather data for Muncie, IN
    location = "40.1934,-85.3864"
    url = f"https://api.weather.gov/points/{location}" # uses f-string for formatting
    context = ssl._create_unverified_context()

    response = urlopen(url, context=context)
    weatherData = json.loads(response.read())
    
    # forecast_url contains the URL for the 7-day 12-hour forecast
    # pulls the forecast URL from the parsed JSON data, which is nested under the "properties" key
    forecast_url = weatherData["properties"]["forecast"]

    # Second url; fetch the 7-day 12-hour forecast
    forecast_response = urlopen(forecast_url, context=context) # opens the forecast URL
    forecast_data = json.loads(forecast_response.read()) # parses the JSON data from the forecast response

    # Loop through the periods and display required info
    periods = forecast_data["properties"]["periods"] # accesses the list of forecast periods
    for period in periods: # iterates through each period in the list
        print(f"Name: {period['name']}")
        print(f"Temperature: {period['temperature']} {period['temperatureUnit']}")
        print(f"Details: {period['detailedForecast']}\n")

main()