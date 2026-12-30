# Report: surface-code threshold with a matching decoder

## Question

For circuit-level depolarizing noise, at what physical error rate does the logical error rate of the rotated surface code stop improving as the code distance grows?

## Method

- **Code:** rotated surface code, Z-basis memory experiment, d rounds, for d = 3, 5, 7 (Stim `surface_code:rotated_memory_z`).
- **Noise:** depolarizing noise of strength p after every Clifford gate, on data qubits before each round, before measurement, and after reset.
- **Decoder:** minimum-weight perfect matching (PyMatching 2.4.0) on the detector error model, with `decompose_errors=True`.
- **Estimate:** logical error rate = fraction of shots where the predicted observable is wrong. 20,000 shots per point, seeded per point.
- **Grid:** p in {0.002, 0.003, 0.004, 0.005, 0.006, 0.008, 0.010}.

## Numbers (from `results/threshold.csv`)

| p | d = 3 | d = 5 | d = 7 |
|---|---|---|---|
| 0.002 | 0.00345 | 0.00115 | 0.00040 |
| 0.003 | 0.00580 | 0.00340 | 0.00100 |
| 0.004 | 0.01230 | 0.00735 | 0.00410 |
| 0.005 | 0.01660 | 0.01225 | 0.01040 |
| 0.006 | 0.02505 | 0.02135 | 0.01870 |
| 0.008 | 0.03965 | 0.04995 | 0.05185 |
| 0.010 | 0.05930 | 0.08315 | 0.10205 |

## Reading

- Below p = 0.005, larger distance gives a lower logical error rate at every point.
- Between p = 0.006 and p = 0.008, the d = 3 and d = 5 curves cross, and d = 5 and d = 7 cross as well. The threshold therefore lies in this window.
- At p = 0.010 the ordering is reversed: d = 7 is the worst. This is above threshold.

## Limits

- **No error bars.** With 20,000 shots, the binomial standard error near p_L = 0.025 is about 0.001, so the ordering below p = 0.005 is clear. Near the crossing the differences are of the same order as the error, so the exact crossing point is not precise.
- **The threshold is read by eye** from seven points. A proper estimate would fit the standard scaling form over more distances and error rates.
- **One noise model**, one decoder. Other noise models and other decoders (for example union-find, or neural decoders) give different thresholds.
- **Logical error is per memory experiment of d rounds**, not per round.

## Next step (if continued)

Add a learned decoder trained on sampled syndromes, and compare it with matching on the same shots.
