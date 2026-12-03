from pathlib import Path
import numpy as np
from .indices import ndvi

def calculate_ndvi_geotiff(red_path: str, nir_path: str, output_path: str, nodata: float = -9999.0) -> dict:
    try:
        import rasterio
    except ImportError as exc:
        raise RuntimeError("Install optional dependencies with: pip install -e '.[eo]'") from exc
    with rasterio.open(red_path) as red_ds, rasterio.open(nir_path) as nir_ds:
        signature = lambda ds: (ds.width, ds.height, ds.transform, ds.crs)
        if signature(red_ds) != signature(nir_ds):
            raise ValueError("Input rasters must have matching dimensions, transform and CRS")
        red, nir = red_ds.read(1).astype("float32"), nir_ds.read(1).astype("float32")
        valid = np.ones(red.shape, dtype=bool)
        if red_ds.nodata is not None: valid &= red != red_ds.nodata
        if nir_ds.nodata is not None: valid &= nir != nir_ds.nodata
        result = ndvi(red, nir, nodata)
        result[~valid] = nodata
        profile = red_ds.profile.copy()
        profile.update(dtype="float32", count=1, nodata=nodata, compress="deflate")
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        with rasterio.open(output_path, "w", **profile) as dst: dst.write(result, 1)
    values = result[result != nodata]
    return {"output": str(output_path), "valid_pixels": int(values.size),
            "ndvi_min": float(values.min()) if values.size else None,
            "ndvi_max": float(values.max()) if values.size else None,
            "ndvi_mean": float(values.mean()) if values.size else None}
