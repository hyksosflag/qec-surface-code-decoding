"""Surface-code memory experiment: sampling and minimum-weight matching decoding.

Uses Stim to build a noisy circuit and PyMatching to decode it.
"""

import numpy as np
import pymatching
import stim


def make_circuit(distance: int, rounds: int, p: float) -> stim.Circuit:
    """Rotated surface code, Z-basis memory, circuit-level depolarizing noise of strength p."""
    return stim.Circuit.generated(
        "surface_code:rotated_memory_z",
        distance=distance,
        rounds=rounds,
        after_clifford_depolarization=p,
        before_round_data_depolarization=p,
        before_measure_flip_probability=p,
        after_reset_flip_probability=p,
    )


def logical_error_rate(distance: int, p: float, shots: int, seed: int = 0) -> float:
    """Fraction of shots where the matching decoder predicts the wrong logical observable."""
    rounds = distance
    circuit = make_circuit(distance, rounds, p)
    dem = circuit.detector_error_model(decompose_errors=True)
    matcher = pymatching.Matching.from_detector_error_model(dem)

    sampler = circuit.compile_detector_sampler(seed=seed)
    detections, observables = sampler.sample(shots, separate_observables=True)
    predictions = matcher.decode_batch(detections)
    failures = np.any(predictions != observables, axis=1)
    return float(failures.mean())
