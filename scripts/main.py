import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
from folium.plugins import MarkerCluster

df = pd.read_csv("/home/azri/Downloads/oilmapdata.csv")

m = folium.Map(
    location=[df.Latitude.mean(), df.Longitude.mean()],
    zoom_start=3,
    tiles="OpenStreetMap"
)

marker_cluster = MarkerCluster().add_to(m)

for _, row in df.iterrows():
    folium.Marker(
        location=[row['Latitude'], row['Longitude']],
        popup=f"Well Name: {row['wlbWellboreName']}",
        icon=folium.Icon(icon="info-sign")
    ).add_to(marker_cluster)

st_folium(m, width=700)
