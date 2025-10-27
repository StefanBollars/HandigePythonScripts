import csv
import json
import sys
import os

def csv_to_geojson(input_file, output_file):
    features = []

    with open(input_file, newline='', encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            coords = []
            properties = {}

            # loop door de kolommen
            for key, value in row.items():
                if value == "" or value is None:
                    continue

                try:
                    # probeer coördinaten te herkennen (lat/lon kolommen)
                    if key.lower().startswith("lat"):
                        lat = float(value)
                        lon_key = key.lower().replace("lat", "lon")
                        lon = float(row.get(lon_key, ""))
                        coords.append([lon, lat])
                    elif key.lower().startswith("lon"):
                        continue  # lon wordt al verwerkt bij lat
                    else:
                        # alles wat geen coördinaat is → property
                        if key.lower().startswith("private"):
                        	properties[key] = "##"
                        else:
                        	properties[key] = value
                except ValueError:
                    properties[key] = value

            # bepaal geometrie
            if len(coords) == 1:
                geometry = {"type": "Point", "coordinates": coords[0]}
            elif len(coords) > 1:
                geometry = {"type": "LineString", "coordinates": coords}
            else:
                continue  # overslaan als geen coördinaten

            feature = {
                "type": "Feature",
                "properties": properties,
                "geometry": geometry
            }
            features.append(feature)

    geojson = {
        "type": "FeatureCollection",
        "features": features
    }

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(geojson, f, indent=2)

    print(f"GeoJSON opgeslagen in {output_file}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Gebruik: python3 script.py input.csv output.geojson")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    if not os.path.exists(input_file):
        print(f"Fout: {input_file} bestaat niet.")
        sys.exit(1)

    csv_to_geojson(input_file, output_file)
