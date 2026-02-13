import matplotlib.pyplot as plt
import contextily as ctx
from pyproj import Transformer
from matplotlib.lines import Line2D

# 1. SETUP COORDINATE CONVERSION
# Maps usually use Web Mercator (EPSG:3857), but we have Lat/Lon (EPSG:4326).
# We must convert our points to match the map tiles.
transformer = Transformer.from_crs("epsg:4326", "epsg:3857", always_xy=True)

def to_mercator(lon, lat):
    return transformer.transform(lon, lat)

# 2. DEFINE LOCATIONS (Longitude, Latitude)
# Note: Mendlesham area coordinates
raw_locations = {
    "RAF Mendlesham": (1.118, 52.240),      # Adjusted slightly for accuracy
    "Wetheringsett": (1.116, 52.259),
    "Eye Airfield": (1.115, 52.300),        # Eye is slightly NW of Mendlesham
    "Nedging": (0.949, 52.108),
    "Ipswich": (1.152, 52.059),
    "Wilson Crash Site": ( 1.108897, 52.233873),
    "Scotty Crash Site": (0.948138, 52.106816),
    "Cookies Wailing Wall": (1.124502, 52.330055),
    "Sweet Sioux Crash Site": (1.132382, 52.252095),
    "Jack Blackham Landing": (1.113183, 52.256946), # Walter Pooley’s garden at Blacksmiths Meadow in the village of Wetheringsett
    "Carrol Forister Landing": (1.113183, 52.256946),  # Parachuted into a sugar beet field belonging to Wetheringsett Hall
    "Chester Nowakowski Body": (1.041233, 52.081776),  # Found by a tree close to the village of Flowton on 10th June 1944
    "Ernest Tipton Body": (1.044969, 52.048617),       # Found in a field close to Hintlesham on 2nd Aug 1944
    "34th Bomb Group Museum & Middy Railway": (1.117392,  52.250510)

}

# Convert all locations to Map Coordinates
locs = {name: to_mercator(lon, lat) for name, (lon, lat) in raw_locations.items()}

# Calculate bounds for square map
all_x = [coord[0] for coord in locs.values()]
all_y = [coord[1] for coord in locs.values()]
min_x, max_x = min(all_x), max(all_x)
min_y, max_y = min(all_y), max(all_y)

# Add padding and make square
padding = 15000  # meters in Web Mercator
x_range = max_x - min_x
y_range = max_y - min_y
max_range = max(x_range, y_range)

# Center the square on the data
x_center = (min_x + max_x) / 2
y_center = (min_y + max_y) / 2

# Set square bounds
square_min_x = x_center - (max_range / 2) - padding
square_max_x = x_center + (max_range / 2) + padding
square_min_y = y_center - (max_range / 2) - padding
square_max_y = y_center + (max_range / 2) + padding

# 3. CREATE PLOT
fig, ax = plt.subplots(figsize=(16, 16))

# --- Context Locations ---
# # Plot Ipswich
# ax.plot(locs["Ipswich"][0], locs["Ipswich"][1], 's', color='black', markersize=8)
# ax.text(locs["Ipswich"][0], locs["Ipswich"][1] - 2000, "Ipswich",
#         fontsize=11, ha='center', fontweight='bold', color='black',
#         bbox=dict(facecolor='white', alpha=0.7, edgecolor='none', pad=1))

# Plot RAF Mendlesham (Base)
ax.plot(locs["RAF Mendlesham"][0], locs["RAF Mendlesham"][1], '*', color='blue', markersize=20, markeredgecolor='white')
ax.text(locs["RAF Mendlesham"][0] + 1500, locs["RAF Mendlesham"][1], "RAF Mendlesham\n(Home Base)",
        fontsize=12, fontweight='bold', ha='left', va='center', color='darkblue',
        bbox=dict(facecolor='white', alpha=0.8, edgecolor='none', pad=2))

# Plot 34th Bomb Group Museum & Middy Railway
ax.plot(locs["34th Bomb Group Museum & Middy Railway"][0], locs["34th Bomb Group Museum & Middy Railway"][1], 's', color='green', markersize=12, markeredgecolor='white')
ax.annotate("34th Bomb Group Museum\n& Mid-Suffolk Light Railway",
            xy=locs["34th Bomb Group Museum & Middy Railway"], xytext=(locs["34th Bomb Group Museum & Middy Railway"][0] + 6000, locs["34th Bomb Group Museum & Middy Railway"][1] + 4000),
            arrowprops=dict(facecolor='black', shrink=0.05, width=1, headwidth=6),
            fontsize=9, bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="green", alpha=0.9))


# --- Crash Sites ---

# 1. Wilson Crash Sites
ax.plot(locs["Wilson Crash Site"][0], locs["Wilson Crash Site"][1], 'X', color='red', markersize=14, markeredgecolor='white')

ax.annotate("1. Wilson (B-24H #42-52738) \n(23:35-47)\nCrashed  into the Personal Equipment Building at Mendlesham Field",
            xy=locs["Wilson Crash Site"], xytext=(locs["Wilson Crash Site"][0] - 25000, locs["Wilson Crash Site"][1] - 4000),
            arrowprops=dict(facecolor='black', shrink=0.05, width=1, headwidth=6),
            fontsize=9, bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="red", alpha=0.9))

# 2. Sweet Sioux (Wetheringsett)
ax.plot(locs["Wetheringsett"][0], locs["Wetheringsett"][1], 'X', color='red', markersize=14, markeredgecolor='white')
ax.annotate("2. Sweet Sioux\n(23:25)\nCrashed: Wetheringsett",
            xy=locs["Wetheringsett"], xytext=(locs["Wetheringsett"][0] - 15000, locs["Wetheringsett"][1] - 2000),
            arrowprops=dict(facecolor='black', shrink=0.05, width=1, headwidth=6),
            fontsize=10, bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="red", alpha=0.9))

# 3. Jack Blackham Landing (Wetheringsett)
ax.plot(locs["Jack Blackham Landing"][0], locs["Jack Blackham Landing"][1], 'o', color='purple', markersize=10, markeredgecolor='black')
ax.annotate("3. Jack Blackham Parachute Landing: Walter Pooley’s garden",
            xy=locs["Jack Blackham Landing"], xytext=(locs["Jack Blackham Landing"][0] - 25000, locs["Jack Blackham Landing"][1] - 5000),
            arrowprops=dict(facecolor='black', shrink=0.05, width=1, headwidth=6),
            fontsize=10, bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="purple", alpha=0.9))

# 4. Carroll Forister Landing (Wetheringsett)
ax.plot(locs["Carrol Forister Landing"][0], locs["Carrol Forister Landing"][1], 'o', color='purple', markersize=10, markeredgecolor='black')
ax.annotate("4. Carrol Forister Parachute Landing: Sugar Beet Field",
            xy=locs["Carrol Forister Landing"], xytext=(locs["Carrol Forister Landing"][0] - 25000, locs["Carrol Forister Landing"][1] - 3500),
            arrowprops=dict(facecolor='black', shrink=0.05, width=1, headwidth=6),
            fontsize=10, bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="purple", alpha=0.9))


# # 2. Base Attack
# # Plot slightly offset so it doesn't cover the Blue Star
# offset_base = (locs["RAF Mendlesham"][0] - 500, locs["RAF Mendlesham"][1] - 500)
# ax.annotate("2. Base Attack\n(23:25-30)\nCrashed: Tech Site",
#             xy=locs["RAF Mendlesham"], xytext=(locs["RAF Mendlesham"][0] + 5000, locs["RAF Mendlesham"][1] - 3000),
#             arrowprops=dict(facecolor='black', shrink=0.05, width=1, headwidth=6),
#             fontsize=10, bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="red", alpha=0.9))



# 5. Scotty (Nedging)
ax.plot(locs["Nedging"][0], locs["Nedging"][1], 'X', color='red', markersize=14, markeredgecolor='white')
ax.annotate("5. Scotty\n(23:30-45)\nCrashed: Nedging",
            xy=locs["Nedging"], xytext=(locs["Nedging"][0] - 8000, locs["Nedging"][1] + 3000),
            arrowprops=dict(facecolor='black', shrink=0.05, width=1, headwidth=6),
            fontsize=10, bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="red", alpha=0.9))

# 6. Cookie's Wailing Wall (Eye)
ax.plot(locs["Eye Airfield"][0], locs["Eye Airfield"][1], '^', color='orange', markersize=14, markeredgecolor='black')
ax.annotate("6. Cookie's Wailing Wall\n(23:30-45)\nCrash Landing: Eye Airfield",
            xy=locs["Eye Airfield"], xytext=(locs["Eye Airfield"][0] + 4000, locs["Eye Airfield"][1] + 2000),
            arrowprops=dict(facecolor='black', shrink=0.05, width=1, headwidth=6),
            fontsize=10, bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="red", alpha=0.9))



# --- Site of Bodies Recovered ---

# 7. Chester Nowakowski Body (Found by a tree close to the village of Flowton on 10th June 1944)
ax.plot(locs["Chester Nowakowski Body"][0], locs["Chester Nowakowski Body"][1], 'o', color='purple', markersize=10, markeredgecolor='white')
ax.annotate("7. Chester Nowakowski\n(Found: 10 June 1944)\nFlowton",
            xy=locs["Chester Nowakowski Body"], xytext=(locs["Chester Nowakowski Body"][0] - 8000, locs["Chester Nowakowski Body"][1] + 2000),
            arrowprops=dict(facecolor='black', shrink=0.05, width=1, headwidth=6),
            fontsize=9, bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="purple", alpha=0.9))

# 8. Ernest Tipton Body (Found in a field close to Hintlesham on 2nd Aug 1944)
ax.plot(locs["Ernest Tipton Body"][0], locs["Ernest Tipton Body"][1], 'o', color='purple', markersize=10, markeredgecolor='white')
ax.annotate("8. Ernest Tipton\n(Found: 2 Aug 1944)\nHintlesham",
            xy=locs["Ernest Tipton Body"], xytext=(locs["Ernest Tipton Body"][0] - 8000, locs["Ernest Tipton Body"][1] - 4000),
            arrowprops=dict(facecolor='black', shrink=0.05, width=1, headwidth=6),
            fontsize=9, bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="purple", alpha=0.9))


# 4. ADD SCHEMATIC ARROWS (Manually adjusting for Mercator scale)
# Incoming Bomber Stream (Blue)
start_blue = to_mercator(1.118, 52.10)
end_blue = to_mercator(1.118, 52.20)
ax.annotate("", xy=end_blue, xytext=start_blue,
            arrowprops=dict(arrowstyle="->", color='blue', lw=4, alpha=0.4))
ax.text(start_blue[0] + 500, start_blue[1], "Bomber Stream", color='blue', fontsize=10, fontweight='bold', alpha=0.6, rotation=90)

# Intruder Path (Red Dashed)
start_red = to_mercator(1.14, 52.10)
end_red = to_mercator(1.14, 52.22)
ax.annotate("", xy=end_red, xytext=start_red,
            arrowprops=dict(arrowstyle="->", color='red', lw=3, ls='dashed', alpha=0.6))
ax.text(start_red[0] + 1500, start_red[1], "Luftwaffe Intruders", color='darkred', fontsize=10, fontweight='bold', alpha=0.6, rotation=90)

# Set square axis limits
ax.set_xlim(square_min_x, square_max_x)
ax.set_ylim(square_min_y, square_max_y)

# 5. ADD THE BASEMAP
# OpenStreetMap.Mapnik is a clear, standard street map.
# Other options: ctx.providers.CartoDB.Positron (cleaner/grey), ctx.providers.Esri.WorldImagery (satellite)
ctx.add_basemap(ax, source=ctx.providers.OpenStreetMap.Mapnik)

# 6. STYLING & SAVING
ax.set_title("The Night of the Intruder: 7 June 1944\n34th Bomb Group - RAF Mendlesham Area", fontsize=16, pad=20, fontweight='bold')
ax.axis('off') # Turn off axis numbers for a cleaner look

# Custom Legend
custom_lines = [Line2D([0], [0], color='blue', marker='*', markersize=10, lw=0),
                Line2D([0], [0], color='red', marker='X', markersize=10, lw=0),
                Line2D([0], [0], color='orange', marker='^', markersize=10, lw=0)]
ax.legend(custom_lines, ['RAF Mendlesham', 'Aircraft Destroyed', 'Crash Landing'], loc='lower right', framealpha=0.9)

plt.tight_layout()

# Save command
plt.savefig('night_of_the_intruder_map_overlay.png', dpi=300, bbox_inches='tight')

plt.show()