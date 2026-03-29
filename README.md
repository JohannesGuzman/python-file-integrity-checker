# 🔐 Python File Integrity Checker

A simple Python tool that monitors file integrity using SHA-256 hashing.  
It detects added, modified, and deleted files within a folder.

---

## 📸 Screenshot

![File Integrity Checker Screenshot](assets/screenshot.png)

## 🚀 Features

- Generate a baseline of file hashes
- Detect modified files
- Detect new files
- Detect deleted files
- Simple command-line interface

---

## 🛠️ Technologies

- Python 3
- hashlib
- pathlib
- argparse
- json

---

## 📂 Project Structure


python-file-integrity-checker/
│
├── src/
│ └── main.py
│
├── assets/
│ └── screenshot.png
│
├── data/               # contains generated baseline.json
│
├── README.md
├── LICENSE
├── .gitignore
└── requirements.txt


---

## ▶️ Usage

### 1. Create baseline

```bash
python src/main.py --init <folder_path>
```

### 2. Check integrity

```bash
python src/main.py --check <folder_path>
```

---

## 🧪 Example

```bash
python src/main.py --init test_folder
python src/main.py --check test_folder
```

Example output:

```bash
[NEW] newfile.txt
[DELETED] file2.txt
[MODIFIED] file1.txt
```

---
## Notes
The baseline is stored in data/baseline.json
Running --init will overwrite the previous baseline
Designed as a simple educational cybersecurity-related tool
## Author

Johannes Guzman