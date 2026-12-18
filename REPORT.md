
# Computational Inventory & Reliability Audit of the HUST-OBC Oracle Bone Script Dataset

## 1. Research Scope & Pivot
The original project proposal targeted scribal workshop specialization in Shang dynasty *jiaguwen* (oracle bone script) using Structural Topic Modeling (STM) on full divination inscriptions and metadata (scribal group, royal reign period I–V, and bone type) from **Yinqi Wenyuan** and **CHANT**. Because **Yinqi Wenyuan** has limited bulk export and **CHANT** is restricted behind institutional licensing, neither database was accessible for local bulk download during this study.

An alternative open-access repository, **cuicaihao/Deep-Learning-for-Oracle-Bone-Script-Recognition**, was evaluated but found to contain only 1,602 isolated character images without inscription context or historical metadata. To maintain a **fully reproducible, locally executed pipeline**, the project pivoted to **HUST-OBC** (Huazhong University of Science and Technology Oracle Bone Character Dataset).

> **Revised Research Question:** *What is the scale, class distribution, and structural integrity of the HUST-OBC dataset when audited through a reproducible Python pipeline, and what data-quality or decipherment biases affect downstream computational paleography?*

## 2. Data & Reproducible Pipeline
All processing was executed locally on macOS using **Python 3.15** and **pandas 3.1.1** inside `~/Desktop/cl_final/` pointing to `HUST-OBC/`:

1. **`clean_data.py` (Initial Shallow Scan):** Scanned immediate subfolders inside `HUST-OBC/deciphered` for image extensions (`.png`, `.jpg`, `.jpeg`, `.bmp`, `.tif`, `.tiff`), counted images per numeric character ID, and exported `hust_obc_inventory.csv`.
2. **`analyze_inventory.py` (Class Imbalance Audit):** Loaded `hust_obc_inventory.csv` and computed summary statistics (mean, median, min/max) and frequency thresholds (`< 10`, `>= 50`, and `>= 100` images per class).
3. **`check_all_folders.py` (Recursive Validation & Full Inventory):** Used `os.walk()` to recursively scan `deciphered/`, `undeciphered/`, and `GuoXueDaShi_1390/`, and inspected the zero-image anomaly flagged in Step 2 (`HUST-OBC/deciphered/1374_1375`).

## 3. Empirical Results

### 3.1 Full Dataset Composition (`check_all_folders.py`)

| Subset Folder | Non-Empty Folders | Total Images | Share of Core Corpus |
| :--- | ---: | ---: | ---: |
| `deciphered/` | 1,781 | 77,064 | 55.0% |
| `undeciphered/` | 9,408 | 62,989 | 45.0% |
| `GuoXueDaShi_1390/` *(auxiliary)* | 1,390 | 5,019 | — |
| **Core Total** | **11,189** | **140,053** | **100.0%** |

### 3.2 Class Distribution in `deciphered/` (`analyze_inventory.py`)
The initial shallow inventory scanned **1,588** top-level character folders (**62,682** images):
* **Central tendency:** Mean **39.5** images/class | Median **29.0** images/class
* **Extremes:** Maximum **307** images (`ID 0508`) | Minimum **0** images (`ID 1374_1375`)
* **Top 5 most frequent IDs:** `0508` (307), `1174` (295), `1182` (246), `1051` (209), `1252` (199)
* **Sparse classes (`< 10` images):** **491** classes (**30.9%**)
* **Mid-sized classes (`>= 50` images):** **508** classes (**32.0%**)
* **High-resource classes (`>= 100` images):** **143** classes (**9.0%**)

## 4. Reliability Evaluation & Critical Bias Analysis

### 4.1 Empirical Pipeline Debugging: Shallow vs. Recursive Scan
When `analyze_inventory.py` flagged **`ID 1374_1375`** as having **`0` images**, manual inspection via `check_all_folders.py` revealed it was **not empty**—it contained **two nested subfolders (`1374` and `1375`)**.

| Scan Method | Script | `deciphered/` Folders | `deciphered/` Images | Difference |
| :--- | :--- | ---: | ---: | ---: |
| Shallow (`os.listdir`) | `clean_data.py` | 1,588 | 62,682 | −14,382 images (−18.7%) |
| Recursive (`os.walk`) | `check_all_folders.py` | 1,781 | 77,064 | Ground truth |

**Lesson:** Even simple dataset inventories require recursive traversal and explicit anomaly checks on zero-count classes; otherwise, nearly **18.7%** of the deciphered images are silently dropped before training any model.

### 4.2 Epigraphic Biases & "Robust Report of Failure"
1. **Severe Decipherment Gap:** **45.0%** of the core HUST-OBC corpus (**62,989 / 140,053** images) remains undeciphered across **9,408** separate folders. Any supervised model trained only on `deciphered/` omits nearly half of surviving glyph diversity.
2. **Class Imbalance:** **30.9%** of top-level deciphered classes contain fewer than 10 examples while only **9.0%** have 100 or more, causing naive classifiers to overfit common characters and underperform on rare graphs.
3. **Why Isolated Image Datasets Cannot Answer the Original RQ:** As demonstrated in Malaspina & Zhong (2017) on fifteenth-century woodcuts, computer vision alone tracks *visual shapes*—it only becomes historical evidence when paired with external bibliographical metadata. Because **HUST-OBC** strips away divination sentences, scribal group labels, royal reign periods, and bone types, it is unsuitable for studying Shang scribal workshop specialization via topic modeling.
EOF