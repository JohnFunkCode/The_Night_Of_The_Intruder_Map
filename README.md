# The Night of the Intruder Map

A detailed historical map visualization of the events from **June 7, 1944** - a Luftwaffe intruder raid on the 34th Bomb Group at RAF Mendlesham in Suffolk, England.

## Overview

This project creates an interactive map overlay showing the locations and details of:
- **Aircraft crashes** from the intruder attack
- **Crash landing sites** where crew members survived and parachuted
- **Recovery locations** where crew members were later found
- **Historical landmarks** including the 34th Bomb Group Museum

## Map Contents

### Aircraft Events
1. **Wilson (B-24H #42-52738)** - Crashed into the Personal Equipment Building at Mendlesham Field (23:35-47)
2. **Sweet Sioux** - Crashed at Wetheringsett (23:25)
3. **Jack Blackham** - Parachute landing at Walter Pooley's garden, Wetheringsett
4. **Carrol Forister** - Parachute landing in a sugar beet field, Wetheringsett
5. **Scotty** - Crashed at Nedging (23:30-45)
6. **Cookie's Wailing Wall** - Crash landing at Eye Airfield (23:30-45)

### Recovery Sites
7. **Chester Nowakowski Body** - Found near Flowton on June 10, 1944
8. **Ernest Tipton Body** - Found near Hintlesham on August 2, 1944

### Points of Interest
- **RAF Mendlesham** - Home base of the 34th Bomb Group (marked with blue star)
- **34th Bomb Group Museum & Mid-Suffolk Light Railway** - Historical museum at the former RAF base (marked with green square)

## Map Legend

| Symbol | Meaning |
|--------|---------|
| 🔵 Star | RAF Mendlesham (Home Base) |
| ❌ X | Aircraft Destroyed (Crash Sites) |
| 🔺 Triangle | Crash Landing Sites |
| 🟣 Circle | Parachute Landings & Body Recovery |
| 🟩 Square | 34th Bomb Group Museum |

## Technical Details

### Technologies Used
- **Python 3** - Programming language
- **Matplotlib** - Plotting and visualization
- **Contextily (ctx)** - OpenStreetMap basemap tiles
- **PyProj** - Coordinate system transformations (EPSG:4326 to EPSG:3857)

### Coordinate Systems
- **Input**: WGS 84 (EPSG:4326) - Standard latitude/longitude
- **Map Display**: Web Mercator (EPSG:3857) - Used by OpenStreetMap

### Map Features
- **Square Format**: 16" x 16" figure with equal x/y scale
- **Basemap**: OpenStreetMap (Mapnik style) for accurate geographical context
- **Annotations**: Detailed labels with arrows pointing to each location
- **Resolution**: 300 DPI for high-quality printing

## Map Image

![The Night of the Intruder Map](night_of_the_intruder_map.png)

## Running the Script

```bash
python night_of_the_intruder_map.py
```

This will:
1. Convert all coordinates from lat/lon to Web Mercator projection
2. Create a square map with all locations marked and annotated
3. Add directional arrows showing the bomber stream and intruder paths
4. Save the result as `night_of_the_intruder_map_overlay.png` (300 DPI)
5. Display the map in a window

## Pillow-Stylized Variant

Use the Pillow-based vintage filter in `stylized_alternative_2.py` to post-process the rendered map into a faded WWII look.

- Output file: `night_of_the_intruder_vintage_map_pillow.png`

Run it with:

```bash
python stylized_alternative_2.py
```

## Historical Context

On the night of June 6-7, 1944, Luftwaffe intruders attacked RAF Mendlesham during the height of World War II. This map documents the locations of the aircraft involved, their fates, and the crew members' escape and recovery. It serves as a memorial to those involved in this significant historical event.

## Output

- **Filename**: `night_of_the_intruder_map_overlay.png`
- **Resolution**: 300 DPI
- **Format**: PNG
- **Dimensions**: 16" x 16" (square)

## License

This project is for historical documentation purposes.

## References

- RAF Mendlesham historical records
- 34th Bomb Group archives
- Local Suffolk historical sources
