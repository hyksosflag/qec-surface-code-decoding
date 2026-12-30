# Upload to GitHub (browser)

Create a **private** repository named `qec-surface-code-decoding` on your account (faateemz), then upload the following through **Add file → Upload files**. Dragging a folder can drop its subfolders, so check each folder on GitHub afterwards.

## Files to upload

1. In the repository root:
   - `README.md`
   - `REPORT.md`
   - `run_threshold.py`
   - `requirements.txt`
   - `UPLOAD.md` (optional; you may delete it from the repo after upload)
2. In a folder named `src` (create it by typing `src/placeholder.txt` as a new file, then upload into it; delete the placeholder afterwards):
   - `src/qec.py`
3. In a folder named `tests`:
   - `tests/test_qec.py`
4. In a folder named `results`:
   - `results/threshold.csv`
   - `results/threshold.png`

## Check after upload

Open the repo page. The README should show the threshold figure. If it shows a broken image, the `results` folder is missing or misnamed.

## Run on your laptop

Follow the **Setup** and **Run** sections of the README. Confirm that the regenerated `results/threshold.png` matches the one in the repo.
