import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.qec import logical_error_rate


def test_no_noise_gives_no_logical_errors():
    assert logical_error_rate(distance=3, p=0.0, shots=2000, seed=1) == 0.0


def test_error_rate_increases_with_noise():
    low = logical_error_rate(distance=3, p=0.002, shots=5000, seed=2)
    high = logical_error_rate(distance=3, p=0.01, shots=5000, seed=2)
    assert high > low
