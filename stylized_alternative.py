import io

import matplotlib.pyplot as plt
import contextily as ctx
from pyproj import Transformer
from matplotlib.lines import Line2D
import matplotlib.patheffects as path_effects
from PIL import Image, ImageEnhance, ImageOps, ImageDraw, ImageFilter

# 1. SETUP COORDINATE CONVERSION
transformer = Transformer.from_crs("epsg:4326", "epsg:3857", always_xy=True)

def to_mercator(lon, lat):
    return transformer.transform(lon, lat)

# 2. DEFINE LOCATIONS (Longitude, Latitude)
raw_locations = {
    "RAF Mendlesham": (1.118, 52.240),
    "Wetheringsett": (1.116, 52.259),
    "Eye Airfield": (1.115, 52.300),
    "Nedging": (0.949, 52.108),
    "Ipswich": (1.152, 52.059),
    "Wilson Crash Site": (1.108897, 52.233873),
    "Scotty Crash Site": (0.948138, 52.106816),
    "Cookies Wailing Wall": (1.124502, 52.330055),
    "Sweet Sioux Crash Site": (1.132382, 52.252095),
    "Jack Blackham Landing": (1.113183, 52.256946),
    "Carrol Forister Landing": (1.113183, 52.256946),
    "Chester Nowakowski Body": (1.041233, 52.081776),
    "Ernest Tipton Body": (1.044969, 52.048617),
    "34th Bomb Group Museum & Middy Railway": (1.117392, 52.250510),
    "Will Steward Injured by Scrapnel": (1.117392, 52.250510)  # Meadow Farm where farmer Will Steward was injured by shrapnel from the exploding Sweet Sioux
}

# Convert all locations to Map Coordinates
locs = {name: to_mercator(lon, lat) for name, (lon, lat) in raw_locations.items()}

# Calculate bounds for 24" x 36" poster (2:3 aspect ratio)
all_x = [coord[0] for coord in locs.values()]
all_y = [coord[1] for coord in locs.values()]
min_x, max_x = min(all_x), max(all_x)
min_y, max_y = min(all_y), max(all_y)

padding = 15000
x_range = max_x - min_x
y_range = max_y - min_y

# For 24" x 36" poster: width should be 2/3 of height
x_center = (min_x + max_x) / 2
y_center = (min_y + max_y) / 2

# Determine the larger dimension and scale accordingly
target_aspect = 24.0 / 36.0  # width / height = 0.667
if (x_range / y_range) > target_aspect:
    # x is the limiting factor
    final_x_range = x_range + 2 * padding
    final_y_range = final_x_range / target_aspect
else:
    # y is the limiting factor
    final_y_range = y_range + 2 * padding
    final_x_range = final_y_range * target_aspect

# Shift the map south by 10% of the y-range
y_shift = final_y_range * 0.10
y_center_shifted = y_center - y_shift

square_min_x = x_center - (final_x_range / 2)
square_max_x = x_center + (final_x_range / 2)
square_min_y = y_center_shifted - (final_y_range / 2)
square_max_y = y_center_shifted + (final_y_range / 2)

# 3. CREATE PLOT - VINTAGE STYLE SETUP
plt.style.use('seaborn-v0_8-white')

# Set Global Font to Monospace (Typewriter look)
plt.rcParams['font.family'] = 'monospace'
plt.rcParams['font.weight'] = 'bold'

# Figure size for 24" x 36" poster at 300 DPI (7200 x 10800 pixels)
fig, ax = plt.subplots(figsize=(24, 36))

# Define WWII Style Colors
color_paper = '#FFFFF0'  # Ivory/Parchment
color_ink = '#1a1a1a'    # Near Black
color_danger = '#8B0000' # Dark Red
color_friendly = '#000080' # Navy Blue
color_highlight = '#FF8C00' # Dark Orange

# --- PLOT LOCATIONS ---

def add_vintage_label(ax, text, location, offset, color, arrow_style="->"):
    ax.annotate(
        text,
        xy=location,
        xytext=(location[0] + offset[0], location[1] + offset[1]),
        arrowprops=dict(facecolor='black', arrowstyle=arrow_style, connectionstyle="arc3,rad=0.1"),
        fontsize=18,
        color='black',
        fontweight='normal',
        bbox=dict(boxstyle="round,pad=0.3", fc=color_paper, ec=color, lw=3, alpha=1.0)
    )

# RAF Mendlesham (Base) - Blue Star
ax.plot(locs["RAF Mendlesham"][0], locs["RAF Mendlesham"][1], '*', color=color_friendly, markersize=44, markeredgecolor='white', zorder=5)
ax.text(locs["RAF Mendlesham"][0] + 1500, locs["RAF Mendlesham"][1], "RAF Mendlesham\n(Home Base)",
        fontsize=24, fontweight='bold', ha='left', va='center', color=color_friendly,
        bbox=dict(facecolor=color_paper, alpha=1.0, edgecolor=color_friendly, pad=6))

# 34th Bomb Group Museum
ax.plot(locs["34th Bomb Group Museum & Middy Railway"][0], locs["34th Bomb Group Museum & Middy Railway"][1], 's', color='green', markersize=20, markeredgecolor='white', zorder=5)
add_vintage_label(ax, "34th Bomb Group Museum\n& Mid-Suffolk Light Railway",
                  locs["34th Bomb Group Museum & Middy Railway"], (6000, 4000), 'green')

# --- Crash Sites (Red Xs) ---
crash_sites = [
    ("1. Wilson (B-24H #42-52738)\n(23:35-47)\nCrashed into Personal Equip. Bldg", "Wilson Crash Site", (-25000, -6000)),
    ("2. Sweet Sioux\n(23:25)\nCrashed: Wetheringsett", "Wetheringsett", (-18000, -600)),
    ("5. Scotty\n(23:30-45)\nCrashed: Nedging", "Nedging", (-8000, 3000)),
]

for label, key, offset in crash_sites:
    ax.plot(locs[key][0], locs[key][1], 'X', color=color_danger, markersize=28, markeredgecolor='white', zorder=4)
    add_vintage_label(ax, label, locs[key], offset, color_danger)

# --- People Sites (Purple Dots) ---
landings = [
    ("3. Jack Blackham Landing:\nWalter Pooley's garden", "Jack Blackham Landing", (-28000, -5000)),
    ("4. Carrol Forister Landing:\nSugar Beet Field", "Carrol Forister Landing", (-28000, -2500)),
    ("7. Chester Nowakowski\n(Found: 10 June 1944)\nFlowton", "Chester Nowakowski Body", (-12000, 2000)),
    ("8. Ernest Tipton\n(Found: 2 Aug 1944)\nHintlesham", "Ernest Tipton Body", (-12000, -4000)),
    ("9. Will Steward\nInjured by Scrapnel\nMeadow Farm", "Will Steward Injured by Scrapnel", (-15000, -5000))
]

for label, key, offset in landings:
    ax.plot(locs[key][0], locs[key][1], 'o', color='purple', markersize=18, markeredgecolor='black', zorder=4)
    add_vintage_label(ax, label, locs[key], offset, 'purple')

# --- Special Crash (Orange Triangle) ---
ax.plot(locs["Eye Airfield"][0], locs["Eye Airfield"][1], '^', color=color_highlight, markersize=28, markeredgecolor='black', zorder=4)
add_vintage_label(ax, "6. Cookie's Wailing Wall\n(23:30-45)\nCrash Landing: Eye Airfield",
                  locs["Eye Airfield"], (4000, 2000), color_highlight)

# 4. ADD SCHEMATIC ARROWS (Vintage Style)
start_blue = to_mercator(1.118, 52.10)
end_blue = to_mercator(1.118, 52.20)
ax.annotate("", xy=end_blue, xytext=start_blue,
            arrowprops=dict(arrowstyle="simple,tail_width=0.5,head_width=1.5,head_length=1.5", color=color_friendly, alpha=0.5))
ax.text(start_blue[0] + 500, start_blue[1], "Bomber Stream", color=color_friendly, fontsize=22, fontweight='bold', rotation=90,
        path_effects=[path_effects.withStroke(linewidth=6, foreground=color_paper)])

start_red = to_mercator(1.14, 52.10)
end_red = to_mercator(1.14, 52.22)
ax.annotate("", xy=end_red, xytext=start_red,
            arrowprops=dict(arrowstyle="->", color=color_danger, lw=3, ls='dashed', alpha=0.6))
ax.text(start_red[0] + 1500, start_red[1], "Luftwaffe Intruders", color=color_danger, fontsize=22, fontweight='bold', rotation=90,
        path_effects=[path_effects.withStroke(linewidth=6, foreground=color_paper)])


def apply_pillow_vintage(image):
    """Apply a faded WWII map look with Pillow-only filters."""
    # Stronger desaturation and lower contrast for a faded print feel
    image = ImageEnhance.Color(image).enhance(0.6)
    image = ImageEnhance.Contrast(image).enhance(0.8)
    image = ImageEnhance.Brightness(image).enhance(1.02)

    # Warmer, stronger sepia tint blended with the original
    gray = ImageOps.grayscale(image)
    sepia = ImageOps.colorize(gray, "#2f241c", "#f1e2b8")
    image = Image.blend(image, sepia, 0.5)

    # Stronger paper grain texture
    noise = Image.effect_noise(image.size, 18).convert("L")
    noise_color = ImageOps.colorize(noise, "#cbbf9f", "#f6ecd1")
    image = Image.blend(image, noise_color, 0.16)

    # Vignette / edge darkening
    width, height = image.size
    vignette = Image.new("L", (width, height), 0)
    draw = ImageDraw.Draw(vignette)
    draw.ellipse(
        (-width * 0.1, -height * 0.1, width * 1.1, height * 1.1),
        fill=255
    )
    vignette = vignette.filter(ImageFilter.GaussianBlur(radius=max(width, height) // 12))
    dark_layer = Image.new("RGB", (width, height), "#2a2015")
    vignette_composite = Image.composite(image, dark_layer, vignette)
    image = Image.blend(image, vignette_composite, 0.35)

    return image


def build_filtered_basemap():
    """Render and stylize the basemap only; overlays will be drawn on top later."""
    temp_fig, temp_ax = plt.subplots(figsize=(24, 36))
    temp_ax.set_xlim(square_min_x, square_max_x)
    temp_ax.set_ylim(square_min_y, square_max_y)

    try:
        ctx.add_basemap(temp_ax, source=ctx.providers.OpenTopoMap, alpha=0.8)
    except Exception:
        print("OpenTopoMap unavailable, switching to CartoDB Positron")
        ctx.add_basemap(temp_ax, source=ctx.providers.CartoDB.Positron)

    temp_ax.set_axis_off()
    buffer = io.BytesIO()
    temp_fig.savefig(buffer, format='png', dpi=300, bbox_inches='tight', facecolor=color_paper)
    plt.close(temp_fig)
    buffer.seek(0)
    base_image = Image.open(buffer).convert("RGB")
    return apply_pillow_vintage(base_image)

# 5. BASEMAP & AESTHETICS
ax.set_xlim(square_min_x, square_max_x)
ax.set_ylim(square_min_y, square_max_y)

basemap_image = build_filtered_basemap()
ax.imshow(
    basemap_image,
    extent=(square_min_x, square_max_x, square_min_y, square_max_y),
    origin='upper',
    zorder=0
)

# Add a faint grid for that "Tactical Map" feel
ax.grid(True, which='major', color='black', alpha=0.2, linestyle='--')

# 6. TITLES AND LEGEND
# Vintage Title Box
title_text = "The Night of the Intruder: 7 June 1944\n34th Bomb Group - RAF Mendlesham Area"
ax.text(0.5, 1.02, title_text, transform=ax.transAxes, ha='center', va='bottom', fontsize=36, fontweight='bold',
        bbox=dict(facecolor=color_paper, edgecolor='black', boxstyle='round,pad=0.5', lw=4))

# Custom Legend
custom_lines = [Line2D([0], [0], color=color_friendly, marker='*', markersize=24, lw=0, markeredgecolor='black'),
                Line2D([0], [0], color=color_danger, marker='X', markersize=24, lw=0, markeredgecolor='black'),
                Line2D([0], [0], color=color_highlight, marker='^', markersize=24, lw=0, markeredgecolor='black'),
                Line2D([0], [0], color='purple', marker='o', markersize=24, lw=0, markeredgecolor='black')]

from matplotlib.transforms import ScaledTranslation
# Shift the legend 1 inch left and 1 inch up from the axes lower-right corner.
# ScaledTranslation(-1, 1, fig.dpi_scale_trans) offsets by exactly 1 inch in each direction.
_legend_transform = ax.transAxes + ScaledTranslation(-1, 1, fig.dpi_scale_trans)
leg = ax.legend(custom_lines, ['RAF Mendlesham', 'Aircraft Destroyed', 'Crash Landing', 'Airmen Location'],
                loc='lower right',
                bbox_to_anchor=(1, 0),
                bbox_transform=_legend_transform,
                borderaxespad=0,
                frameon=True, fontsize=20)
leg.get_frame().set_facecolor(color_paper)
leg.get_frame().set_edgecolor('black')

# Turn off axis labels but keep the line border
ax.set_axis_off()
# Add a border rectangle
rect = plt.Rectangle((0, 0), 1, 1, transform=ax.transAxes, linewidth=4, edgecolor='black', facecolor='none')
ax.add_patch(rect)


plt.tight_layout()
output_path = 'night_of_the_intruder_vintage_map_pillow.png'
plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor=color_paper)
plt.show()
