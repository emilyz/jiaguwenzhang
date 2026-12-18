
# Computational Inventory & Reliability Audit of the HUST-OBC Oracle Bone Script Dataset

This repository contains the reproducible Python pipeline, generated inventory data, and final research report for a computational literacy project auditing the **HUST-OBC** (Huazhong University of Science and Technology Oracle Bone Character) dataset.

## Research Context & Pivot
The original research plan sought to investigate scribal workshop specialization in Shang dynasty *jiaguwen* (oracle bone script) using Structural Topic Modeling (STM) on full divination inscriptions and metadata (scribal group, royal reign period I–V, and bone type) from **Yinqi Wenyuan** and **CHANT**. Due to access and bulk-export restrictions on those databases, the project pivoted to **HUST-OBC**—an open-access dataset of isolated oracle bone character images.

Accordingly, this project serves as both an **empirical dataset audit** and a **robust report of failure** documenting why isolated character-image corpora cannot substitute for annotated inscription texts when answering historical questions about scribal workshops.

## Repository Contents

| File | Description |
| :--- | :--- |
| `README.md` | Project overview, repository map, environment details, and reproduction instructions. |
| `report.md` | Main documentation: full research narrative, pivot trail, empirical findings, reliability audit, bias analysis, and humanities discussion. |
| `clean_data.py` | **Step 1 (Initial Shallow Scan):** Scans top-level subfolders in `HUST-OBC/deciphered/` for image files and outputs `hust_obc_inventory.csv`. |
| `analyze_inventory.py` | **Step 2 (Class Imbalance Audit):** Reads `hust_obc_inventory.csv` and prints summary statistics (mean, median, extremes, sparse vs. high-resource class counts). |
| `check_all_folders.py` | **Step 3 (Recursive Validation & Full Inventory):** Uses `os.walk()` to recursively scan `deciphered/`, `undeciphered/`, and `GuoXueDaShi_1390/`, and inspects the `1374_1375` zero-image anomaly. |
| `hust_obc_inventory.csv` | Generated output dataset from `clean_data.py` listing numeric character IDs and shallow-scan image counts. |

## External Data Source
Raw image files from **HUST-OBC** are not redistributed inside this repository due to repository size limits. To reproduce the pipeline locally:
1. Obtain the open-access **HUST-OBC** dataset (`deciphered/`, `undeciphered/`, and `GuoXueDaShi_1390/`).
2. Place the extracted `HUST-OBC/` folder in the root directory of this repository (same level as the `.py` scripts).
3. Consult `HUST-OBC/Source.txt` inside the downloaded archive for original source attribution.

## Environment & Dependencies
Executed and verified locally on macOS with:
* **Python:** `3.15`
* **pandas:** `3.1.1` *(with `numpy 2.5.4`)*

To install `pandas` if needed:
```bash
pip3 install pandas