import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
from folium.plugins import MarkerCluster

df = pd.read_csv("/home/azri/Downloads/oilmapdata.csv")

centlat, centlon = 58.701907, 2.232595



def map_show(centlat, centlon):
    m = folium.Map(
        location=[df.Latitude.mean(), df.Longitude.mean()],
        zoom_start=3,
        tiles="OpenStreetMap"
    )

    marker_cluster = MarkerCluster().add_to(m)

    centlat, centlon = centlat, centlon

    for _, row in df.iterrows():
        folium.Marker(
            location=[row['Latitude'], row['Longitude']],
            popup=f"Well Name: {row['wlbWellboreName']}",
            icon=folium.Icon(icon="info-sign")
        ).add_to(marker_cluster)
        loc = [[centlat,centlon],[row['Latitude'], row['Longitude']]]
        line = folium.PolyLine(locations=loc, color="blue",)
        line.add_to(marker_cluster)
        #REMEMBER TO ADD CENTER POINT MARKER INTO MAP
    return st_folium(m,use_container_width=True,height=300, key="map")

mapdata = map_show(centlat, centlon)