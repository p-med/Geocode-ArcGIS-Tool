# -*- coding: utf-8 -*-
"""
Created on Thu May 22 09:22:32 2025

@author: pmedina
"""
#import arcpy
import pandas as pd #For data manipulation
from geopy.geocoders import Nominatim #For geocoding
import chardet #For detection of file encoding

#Geolocator selection 
#Nominatim is a free and open source alternative
geolocator = Nominatim(user_agent="myapp") 

#Geocode function
def geocode(table, field):
    lat=[] #Latitude list
    lon=[] #Longitude list
    progress = 0 #Progress percentage
    total = len(table)
    #For each row
    for index, row in table.iterrows():
        #Geolocate passing the address field for the geolocator
        location = geolocator.geocode(row[field], timeout=None)
        if location is not None: #If the geolocator returns a valid value
            latitude = location.latitude #extract the latitude value
            longitude = location.longitude #Extract the longitude value
            lat.append(latitude) #Append it to the lat list
            lon.append(longitude) #Append it to the long list
        else: #If the function returns an invalid value
        #Set the values a 0,0
            lat.append(0)
            lon.append(0)
        progress += 1
        percentage = progress/total*100
        #print("%.2f %%" % percentage, end="\r", flush=True)
        print(" " * 50, end="\r", flush=True) # Clear the line
        print(f"{percentage:.2f} %", end="\r", flush=True)
    #Return the list
    return lat, lon

def main():
    table = input("Table name (xlsx or csv): ")   
    
    with open(table, 'rb') as f:
        data = f.read()
    
    encoding_result = chardet.detect(data)
    
    if ("csv" in table):
        df = pd.read_csv(table, encoding=encoding_result['encoding'])
    elif ("xlsx" in table):
        sheet = input("Sheet name: ")
        df = pd.read_excel(table, sheet_name = sheet, header = 0)
    
    field = input("Address field: ")
        
    
    coordinates = geocode(df, field)
    
    df["lat"] = coordinates[0]
    df["lon"] = coordinates[1]
    
    df.to_csv("geocoded_data.csv")
    
    
    
