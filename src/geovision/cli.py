import argparse, json
from .raster import calculate_ndvi_geotiff
from .catalog import search_sentinel2

def main():
    parser = argparse.ArgumentParser(prog="geovision")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("ndvi")
    p.add_argument("--red", required=True); p.add_argument("--nir", required=True); p.add_argument("--out", required=True)
    s = sub.add_parser("stac-search")
    s.add_argument("--bbox", required=True, help="min_lon,min_lat,max_lon,max_lat")
    s.add_argument("--start", required=True); s.add_argument("--end", required=True)
    s.add_argument("--cloud", type=float, default=30); s.add_argument("--limit", type=int, default=20)
    args = parser.parse_args()
    if args.command == "ndvi": result = calculate_ndvi_geotiff(args.red, args.nir, args.out)
    else: result = search_sentinel2([float(x) for x in args.bbox.split(",")], args.start, args.end, args.cloud, args.limit)
    print(json.dumps(result, indent=2))
if __name__ == "__main__": main()
