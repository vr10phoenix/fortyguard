import json
import folium
import branca.colormap as cm
from folium import Element

# 1. Load GeoJSON payload
with open("heatmap_result.json", "r") as f:
    payload = json.load(f)

map_geojson = payload.get("map_data", payload)
features = map_geojson.get("features", [])

if not features:
    raise ValueError("No GeoJSON features found in heatmap_result.json")

# 2. Extract temperatures for gradient scaling
target_key = "average_temperature"
tile_temps = [float(f["properties"][target_key]) for f in features if f["properties"].get(target_key) is not None]

min_temp = min(tile_temps) - 0.5
max_temp = max(tile_temps) + 0.5

# 3. High-End Perceptually Uniform Colormap (Inferno/Magma style)
colormap = cm.LinearColormap(
    colors=['#000004', '#51127c', '#b63679', '#fb8861', '#fcffa4'],
    vmin=min_temp,
    vmax=max_temp
)
colormap.caption = "FortyGuard Microclimate Average Temperature (°C)"

# 4. Map Setup (Esri Dark Gray Canvas - No Watermark)
center_coords = [40.7115, -74.0100]
m = folium.Map(
    location=center_coords,
    zoom_start=15,
    tiles="https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Base/MapServer/tile/{z}/{y}/{x}",
    attr="Tiles &copy; Esri &mdash; Esri, DeLorme, NAVTEQ"
)

# 5. Styling & Multi-Metric Tooltip per Tile (Sleek UI)
def style_function(feature):
    val = float(feature["properties"].get(target_key, min_temp))
    return {
        "fillColor": colormap(val),
        "color": "white",         
        "weight": 0.3,            
        "fillOpacity": 0.85       
    }

folium.GeoJson(
    map_geojson,
    style_function=style_function,
    tooltip=folium.GeoJsonTooltip(
        fields=["tile_id", "average_temperature", "min_temperature", "max_temperature"],
        aliases=["Tile ID:", "Avg Temp (°C):", "Min Temp (°C):", "Max Temp (°C):"],
        style="background-color: #222222; color: #ffffff; font-family: 'Inter', sans-serif; border-radius: 4px; box-shadow: 3px 3px 10px rgba(0,0,0,0.5);",
        localize=True
    )
).add_to(m)

colormap.add_to(m)

# 6. Inject Custom HTML Dashboard Title Overlay
title_html = '''
             <div style="font-family: 'Inter', sans-serif; background-color: #111111; 
             border: 1px solid #333333; border-radius: 8px; padding: 15px; 
             position: absolute; top: 20px; left: 50px; z-index: 9999; 
             box-shadow: 0px 4px 15px rgba(0,0,0,0.6); color: white;">
             <h3 style="margin-top: 0; margin-bottom: 5px; font-size: 20px; font-weight: 700;">
             🌡️ ThermaLoad: Hyperlocal Heat Trap Detector</h3>
             <span style="font-size: 13px; font-weight: 400; color: #aaaaaa;">
             High-Resolution 10m² Thermal Segmentation | FortyGuard AI</span>
             </div>
             '''
m.get_root().html.add_child(Element(title_html))

# 7. Export to HTML
m.save("fortyguard_heatmap.html")
print("Professional interactive heatmap saved to fortyguard_heatmap.html")