# GeoVision-Lab
**Reproducible satellite-image analysis with Python**

GeoVision-Lab is an open-source starter platform for Earth-observation workflows. The first release focuses on Sentinel-2 STAC discovery and a transparent NDVI workflow for red/NIR GeoTIFF bands.

## Working MVP
- Search a STAC catalogue by bounding box, date interval and cloud-cover limit.
- Calculate NDVI from co-registered red and near-infrared rasters.
- Export a GeoTIFF and JSON summary.
- CLI and unit tests.

## Install
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev,eo]"
geovision ndvi --red data/red.tif --nir data/nir.tif --out outputs/ndvi.tif
geovision stac-search --bbox 8.9,48.4,9.2,48.6 --start 2026-06-01 --end 2026-06-30
pytest
```

STAC uses the Copernicus Data Space catalogue. Provider endpoints and access policies may change; consult the provider docs.

## NDVI
NDVI = (NIR - Red) / (NIR + Red). Zero denominators are NoData. Inputs must have matching dimensions, transform and CRS. This MVP does not perform atmospheric correction, cloud masking, resampling or uncertainty estimation.

## Structure
- `src/geovision/indices.py`: NumPy NDVI
- `src/geovision/raster.py`: Rasterio GeoTIFF I/O
- `src/geovision/catalog.py`: STAC search
- `src/geovision/cli.py`: command line
- `tests/`: tests

## Data sources
- Copernicus Data Space: https://dataspace.copernicus.eu/
- STAC: https://stacspec.org/
- Sentinel-2: https://sentinels.copernicus.eu/web/sentinel/missions/sentinel-2

Satellite indices are proxies, not ground truth. Validate against field observations and document sensor, processing level, date, cloud mask, CRS and resolution.
