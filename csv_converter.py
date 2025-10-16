"""
csv_converter.py

Convert every sheet of every .xlsx or .xls file to individual .csv files.
It will check for all sheet and convert them to csv files.

Usage:
    # Interactive mode (no arguments needed)
    csv-converter
    python csv_converter.py

    # Single file (command line)
    csv-converter /path/to/file.xlsx
    python csv_converter.py /path/to/file.xls

    # Entire directory tree (command line)
    csv-converter /path/to/folder
    python csv_converter.py /path/to/folder

    # Help
    csv-converter --help
    python csv_converter.py --help
"""

import sys
import os
from pathlib import Path
import pandas as pd
import logging
import questionary
from title import title

logging.basicConfig(level=logging.INFO)

def convert_workbook(xlsx_path: Path) -> None:
    """Convert one workbook."""
    root_dir = os.path.dirname(__file__)
    output_dir = os.path.join(root_dir, "files", "csv")
    os.makedirs(output_dir, exist_ok=True)
    try:
        xl_file = pd.ExcelFile(xlsx_path)
    except Exception as exc:
        logging.error(f"SKIP: {xlsx_path}  ({exc})")
        return

    for sheet in xl_file.sheet_names:
        df = xl_file.parse(sheet_name=sheet, dtype=str)
        # Create output filename with original filename and sheet name
        out_file = os.path.join(output_dir, f"{xlsx_path.stem}_{sheet}.csv")
        df.to_csv(out_file, index=False, encoding="utf-8")
        logging.info(f"CREATED: {out_file}")

def help():
    logging.info(__doc__)
    sys.exit(0)

def main(files: list[Path]) -> None:
    """Convert Excel files to CSV."""
    if not files:
        print("❌ No files provided.")
        sys.exit(1)

    print(f"📊 Converting {len(files)} Excel file(s)...")

    for excel_file in files:
        convert_workbook(excel_file)

    print(f"✅ Conversion complete! Processed {len(files)} file(s).")

def get_files_interactive() -> list[Path]:
    """Interactively browse and select Excel files starting from current directory."""
    print("🤖 Welcome to CSV Converter!")
    print(title)
    print("This tool converts Excel files (.xlsx, .xls) to CSV files.\n")

    current_dir = Path.cwd()
    selected_files = []
    history = [current_dir]  # Keep track of navigation history

    while True:
        # Get directory contents
        try:
            all_items = list(current_dir.iterdir())
        except PermissionError:
            print(f"❌ Permission denied accessing: {current_dir}")
            if len(history) > 1:
                current_dir = history[-2]
                history.pop()
                continue
            else:
                print("❌ Cannot access any directories.")
                sys.exit(1)

        # Separate directories and files
        directories = [item for item in all_items if item.is_dir()]
        excel_files = [item for item in all_items if item.is_file() and item.suffix.lower() in {".xlsx", ".xls"}]

        # Create display choices
        choices = []
        choice_values = {}

        # Always add back option at the top (for direct exploration feel)
        if current_dir != current_dir.parent:  # Not at filesystem root
            choices.append("⬆️  .. (Go up)")
            choice_values["⬆️  .. (Go up)"] = ".."

        # Add option to go to a different directory
        choices.append("🏠 Go to directory...")
        choice_values["🏠 Go to directory..."] = "goto"

        # Add directories for navigation
        for dir_item in sorted(directories):
            try:
                rel_path = dir_item.relative_to(Path.cwd()) if dir_item.is_relative_to(Path.cwd()) else dir_item
                choices.append(f"📁 {dir_item.name}/")
                choice_values[f"📁 {dir_item.name}/"] = dir_item
            except (OSError, ValueError):
                choices.append(f"📁 {dir_item.name}/")
                choice_values[f"📁 {dir_item.name}/"] = dir_item

        # Add Excel files for selection
        for i, file_item in enumerate(sorted(excel_files), 1):
            try:
                rel_path = file_item.relative_to(Path.cwd()) if file_item.is_relative_to(Path.cwd()) else file_item
                size_mb = file_item.stat().st_size / (1024 * 1024)
                status = "✅ Selected" if file_item in selected_files else "⬜ Unselected"
                choices.append(f"{status} {i:2d}. {rel_path} ({size_mb:.1f} MB)")
                choice_values[f"{status} {i:2d}. {rel_path} ({size_mb:.1f} MB)"] = file_item
            except (OSError, ValueError):
                status = "✅ Selected" if file_item in selected_files else "⬜ Unselected"
                choices.append(f"{status} {i:2d}. {file_item.name}")
                choice_values[f"{status} {i:2d}. {file_item.name}"] = file_item

        # Add action options
        if selected_files:
            choices.append("🚀 Convert Selected Files")
            choice_values["🚀 Convert Selected Files"] = "convert"
        choices.append("❌ Cancel")
        choice_values["❌ Cancel"] = "cancel"

        # Show current directory and get user choice
        try:
            rel_current = current_dir.relative_to(Path.cwd()) if current_dir.is_relative_to(Path.cwd()) else current_dir
            print(f"\n📂 Current Directory: {rel_current}")
        except (OSError, ValueError):
            print(f"\n📂 Current Directory: {current_dir}")

        print(f"📊 Found {len(excel_files)} Excel file(s) | ✅ Selected: {len(selected_files)}")

        choice = questionary.select(
            "Direct exploration (⬆️ back, 🏠 jump, 📁 browse, ✅ select) - choose action:",
            choices=choices
        ).ask()

        if choice is None or choice == "❌ Cancel":
            if selected_files:
                confirm = questionary.confirm(
                    f"Convert {len(selected_files)} selected file(s)?"
                ).ask()
                if confirm:
                    return selected_files
            print("👋 Goodbye!")
            sys.exit(0)

        selected_option = choice_values[choice]

        if selected_option == "..":
            # Go up one level
            current_dir = current_dir.parent
            if current_dir in history:
                history = history[:history.index(current_dir) + 1]
            else:
                history.append(current_dir)
            continue

        elif selected_option == "goto":
            # Go to a custom directory
            goto_path = questionary.text(
                "Enter the full path to navigate to:",
                validate=lambda x: Path(x).exists() and Path(x).is_dir()
            ).ask()

            if goto_path:
                current_dir = Path(goto_path)
                history.append(current_dir)
            continue

        elif isinstance(selected_option, Path) and selected_option.is_dir():
            # Navigate into directory
            current_dir = selected_option
            if current_dir not in history:
                history.append(current_dir)
            continue

        elif isinstance(selected_option, Path) and selected_option.is_file():
            # Toggle file selection
            if selected_option in selected_files:
                selected_files.remove(selected_option)
            else:
                selected_files.append(selected_option)
            continue

        elif selected_option == "convert":
            # Convert selected files
            if selected_files:
                return selected_files
            else:
                print("❌ No files selected for conversion.")
                continue

def main_cli() -> None:
    """Entry point for the csv-converter command."""
    # If no arguments provided, use interactive mode
    if len(sys.argv) == 1:
        try:
            path = get_files_interactive()
            main(path)
        except KeyboardInterrupt:
            print("\n\n👋 Operation cancelled by user.")
            sys.exit(0)
    elif len(sys.argv) == 2:
        # Check if it's a help request
        if sys.argv[1] in ["--help", "-h", "help"]:
            help()
        else:
            # Use provided path (single file or directory)
            path = Path(sys.argv[1])
            if not path.exists():
                print(f"❌ Error: Path '{path}' does not exist.")
                sys.exit(1)

            if path.is_file() and path.suffix.lower() in {".xlsx", ".xls"}:
                files = [path]
            elif path.is_dir():
                files = list(path.glob("*.xlsx")) + list(path.glob("*.xls"))
                if not files:
                    print(f"❌ No Excel files found in directory: {path}")
                    sys.exit(1)
            else:
                print(f"❌ Error: '{path}' is not a valid file or directory.")
                sys.exit(1)

            main(files)
    else:
        print("❌ Error: Too many arguments provided.")
        print("💡 Use: csv-converter [path] or run without arguments for interactive mode.")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) == 1:
        try:
            files = get_files_interactive()
            main(files)
        except KeyboardInterrupt:
            print("\n\n👋 Operation cancelled by user.")
            sys.exit(0)
    elif len(sys.argv) == 2:
        path = Path(sys.argv[1])
        if not path.exists():
            print(f"❌ Error: Path '{path}' does not exist.")
            sys.exit(1)

        if path.is_file() and path.suffix.lower() in {".xlsx", ".xls"}:
            files = [path]
        elif path.is_dir():
            files = list(path.glob("*.xlsx")) + list(path.glob("*.xls"))
            if not files:
                print(f"❌ No Excel files found in directory: {path}")
                sys.exit(1)
        else:
            print(f"❌ Error: '{path}' is not a valid file or directory.")
            sys.exit(1)

        main(files)
    else:
        help()
