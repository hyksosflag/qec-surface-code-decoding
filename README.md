# Surface-code threshold with a matching decoder

A small simulation of the **rotated surface code** under circuit-level noise, decoded with minimum-weight perfect matching. It measures how the logical error rate depends on the physical error rate for code distances 3, 5 and 7, and locates the threshold, the point where larger codes start to do better.

Built as a study project for a PhD application in quantum error correction. It is a reproduction of a standard experiment, not a new decoder.

## Result

![Surface-code threshold](results/threshold.png)

The curves cross between p = 0.006 and p = 0.008. Details and limits are in [REPORT.md](REPORT.md).

## Setup

You need Python 3.10 or later.

```bash
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Windows (Git Bash) or macOS/Linux:
source .venv/Scripts/activate   # or: source .venv/bin/activate
pip install -r requirements.txt
```

If PowerShell refuses to run the activation script, run this once and try again:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

## Run

Full run (about 3 seconds in the cloud environment; a few seconds on a laptop):

```bash
python run_threshold.py
```

This writes `results/threshold.csv` and `results/threshold.png`. For a quick check with fewer shots:

```bash
python run_threshold.py --shots 2000
```

Run the tests:

```bash
pip install pytest
pytest -q
```

## Files

```
src/qec.py              circuit construction, sampling, matching decoder
run_threshold.py        sweep over distances and error rates, writes CSV and plot
tests/test_qec.py       sanity checks (no noise gives no errors; error rate grows with noise)
results/                output of the full run
REPORT.md               numbers, method, limits
requirements.txt        pinned packages
UPLOAD.md               which files to upload to GitHub, in order
```

## Method in one paragraph

A rotated surface code of distance d is run for d rounds of syndrome extraction in the Z basis. Stim generates the noisy circuit with depolarizing noise of strength p on every gate and measurement. PyMatching builds a matching graph from the detector error model and decodes each sampled syndrome. A shot counts as a failure when the predicted logical observable differs from the true one.
