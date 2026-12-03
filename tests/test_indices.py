import numpy as np
import pytest
from geovision.indices import ndvi

def test_ndvi_known_values():
    result = ndvi(np.array([1, 0]), np.array([3, 0]))
    assert result[0] == pytest.approx(0.5)
    assert result[1] == -9999

def test_shape_mismatch():
    with pytest.raises(ValueError): ndvi(np.ones((2,2)), np.ones((3,3)))
