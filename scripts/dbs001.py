import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
from folium.plugins import MarkerCluster

from pathlib import Path

BASE_DIR = Path("/media/azri/2_AquaRegia/Python Wasteland/myunbd2/scripts")
ASSET_DIR = BASE_DIR / "asset"

with open(ASSET_DIR / "welcome.md", "r", encoding="utf-8") as f:
    md_content = f.read()


#st.title('Malaysia Unbound')

#st.logo(image="/media/azri/2_AquaRegia/Python Wasteland/myunbd2/scripts/asset/logo.png")

df = pd.read_csv("/home/azri/Downloads/oilmapdata.csv")

def map_show():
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

    return st_folium(m,use_container_width=True,height=300, key="map")
    

st.set_page_config(
    page_title= 'Malaysia Unbound Mapped',
    layout="centered",
    page_icon="/media/azri/2_AquaRegia/Python Wasteland/myunbd2/scripts/asset/icon.png"
)

with st.container():
    col1, col2 = st.columns([1,5])
    with col1:
        st.markdown(' ')
        st.markdown(' ')
        st.image(image="/media/azri/2_AquaRegia/Python Wasteland/myunbd2/scripts/asset/logo.png", width= 70)
    with col2:
        st.title("Malaysia Unbound")
    st.divider()

with st.container():
    cola, colb = st.columns([3,2])
    with cola:
        mapdata = map_show()
    with colb:
        if mapdata and mapdata.get("last_object_clicked"):
            st.session_state["lat"] = mapdata["last_object_clicked"]["lat"]
            st.session_state["lng"] = mapdata["last_object_clicked"]["lng"]


        if "lat" in st.session_state:
            lat = st.session_state["lat"]
            lng = st.session_state["lng"]

            selected = df.iloc[
                ((df.Latitude - lat)**2 + (df.Longitude - lng)**2).idxmin()
            ]
            st.subheader("Details on Well:")
            image_path = ASSET_DIR / selected["Pics"]
            st.image(image=image_path,width=200)
            st.write(selected["Description"])
            
        else:
            st.info("Click a marker to see details")
    st.divider()

with st.container():
    st.markdown("## About *Malaysia Unbound*")
    st.markdown(md_content)
