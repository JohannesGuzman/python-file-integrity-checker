import argparse
import hashlib
import json
from pathlib import Path


BASELINE_FILE = Path("data/baseline.json")


def calculate_file_hash(file_path):
    """
    Calculate the SHA-256 hash of a file.
    Returns the hash as a hexadecimal string.
    """
    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            while chunk := file.read(4096):
                sha256.update(chunk)
        return sha256.hexdigest()

    except FileNotFoundError:
        print(f"[ERROR] File not found: {file_path}")
        return None

    except PermissionError:
        print(f"[ERROR] Permission denied: {file_path}")
        return None

    except Exception as error:
        print(f"[ERROR] Unexpected error reading {file_path}: {error}")
        return None


def scan_folder(folder_path):
    """
    Scan all files in a folder recursively and return a dictionary
    with relative file paths as keys and SHA-256 hashes as values.
    """
    folder = Path(folder_path)

    if not folder.exists():
        print(f"[ERROR] Folder does not exist: {folder_path}")
        return None

    if not folder.is_dir():
        print(f"[ERROR] Path is not a folder: {folder_path}")
        return None

    file_hashes = {}

    for file_path in folder.rglob("*"):
        if file_path.is_file():
            file_hash = calculate_file_hash(file_path)
            if file_hash:
                relative_path = file_path.relative_to(folder)
                file_hashes[str(relative_path)] = file_hash

    return file_hashes


def save_baseline(file_hashes):
    """
    Save the baseline dictionary to data/baseline.json.
    """
    try:
        BASELINE_FILE.parent.mkdir(parents=True, exist_ok=True)

        with open(BASELINE_FILE, "w", encoding="utf-8") as file:
            json.dump(file_hashes, file, indent=4)

        print(f"[SUCCESS] Baseline saved to: {BASELINE_FILE}")

    except Exception as error:
        print(f"[ERROR] Could not save baseline: {error}")


def load_baseline():
    """
    Load the baseline dictionary from data/baseline.json.
    """
    try:
        if not BASELINE_FILE.exists():
            print("[ERROR] Baseline file does not exist. Run --init first.")
            return None

        with open(BASELINE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except Exception as error:
        print(f"[ERROR] Could not load baseline: {error}")
        return None


def check_integrity(folder_path):
    """
    Compare the current folder scan against the saved baseline
    and report added, deleted, or modified files.
    """
    baseline_hashes = load_baseline()
    if baseline_hashes is None:
        return

    current_hashes = scan_folder(folder_path)
    if current_hashes is None:
        return

    baseline_files = set(baseline_hashes.keys())
    current_files = set(current_hashes.keys())

    added_files = current_files - baseline_files
    deleted_files = baseline_files - current_files
    common_files = baseline_files & current_files

    changes_found = False

    for file_name in sorted(added_files):
        print(f"[NEW] {file_name}")
        changes_found = True

    for file_name in sorted(deleted_files):
        print(f"[DELETED] {file_name}")
        changes_found = True

    for file_name in sorted(common_files):
        if baseline_hashes[file_name] != current_hashes[file_name]:
            print(f"[MODIFIED] {file_name}")
            changes_found = True

    if not changes_found:
        print("[OK] No changes detected. Folder integrity is intact.")


def main():
    """
    Entry point for the File Integrity Checker.
    Handles command-line arguments.
    """

    parser = argparse.ArgumentParser(
        description="Simple File Integrity Checker (SHA-256 based)"
    )

    parser.add_argument(
        "--init",
        help="Create a baseline for a given folder"
    )

    parser.add_argument(
        "--check",
        help="Check a folder against the baseline"
    )

    args = parser.parse_args()

    if args.init:
        target_path = Path(args.init)

        if target_path.is_file():
            file_hash = calculate_file_hash(target_path)
            if file_hash:
                print(f"[HASH] {target_path.name}: {file_hash}")

        elif target_path.is_dir():
            folder_hashes = scan_folder(target_path)
            if folder_hashes is not None:
                save_baseline(folder_hashes)

        else:
            print(f"[ERROR] Path does not exist: {args.init}")

    elif args.check:
        check_integrity(args.check)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()