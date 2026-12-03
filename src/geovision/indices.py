import numpy as np

def ndvi(red: np.ndarray, nir: np.ndarray, nodata: float = -9999.0) -> np.ndarray:
    """Compute NDVI; zero-denominator and non-finite pixels become nodata."""
    red = np.asarray(red, dtype=np.float32)
    nir = np.asarray(nir, dtype=np.float32)
    if red.shape != nir.shape:
        raise ValueError("red and nir arrays must have identical shapes")
    denominator = nir + red
    out = np.full(red.shape, nodata, dtype=np.float32)
    valid = np.isfinite(red) & np.isfinite(nir) & (denominator != 0)
    out[valid] = (nir[valid] - red[valid]) / denominator[valid]
    return out
