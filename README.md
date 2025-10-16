# CSV Converter

[![GitHub](https://img.shields.io/badge/GitHub-Repo-blue)](https://github.com/arizmuajianisan/csv-converter)
[![Python](https://img.shields.io/badge/Python-3.8-blue)](https://www.python.org/downloads/release/python-380/)
[![License](https://img.shields.io/badge/License-MIT-blue)](https://github.com/arizmuajianisan/csv-converter/blob/main/LICENSE)
[![uv version](https://img.shields.io/badge/uv-0.5.0-blue)](https://github.com/astral-sh/uv)

A powerful, interactive tool for converting Excel files (.xlsx, .xls) to CSV format with a beautiful file explorer interface.

[![asciicast](https://asciinema.org/a/749338.svg)](https://asciinema.org/a/749338)

## 📃 Table of Contents

- [CSV Converter](#csv-converter)
  - [📃 Table of Contents](#-table-of-contents)
  - [🚀 Features](#-features)
  - [📦 Installation](#-installation)
    - [Prerequisites](#prerequisites)
    - [Quick Install](#quick-install)
  - [🎯 Usage](#-usage)
    - [Interactive Mode (Recommended)](#interactive-mode-recommended)
    - [Navigation](#navigation)
    - [Command-Line Mode](#command-line-mode)
    - [Makefile Commands](#makefile-commands)
  - [📁 Project Structure](#-project-structure)
  - [🔧 Requirements](#-requirements)
  - [🤝 Contributing](#-contributing)
  - [📄 License](#-license)
  - [🆘 Support](#-support)

## 🚀 Features

- **Interactive File Explorer**: Navigate through directories like a file manager
- **Multi-File Selection**: Select multiple Excel files for batch conversion
- **Visual Interface**: Beautiful CLI interface using Questionary
- **Directory Navigation**: Use `cd`-like commands to browse folders
- **Progress Tracking**: Real-time feedback on conversion progress
- **Error Handling**: Robust error handling with helpful messages
- **Command-Line Support**: Also works with traditional CLI arguments

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- [uv](https://github.com/astral-sh/uv) package manager

### Quick Install

```bash
# Clone the repository
git clone https://github.com/arizmuajianisan/csv-converter.git
cd csv-converter

# Install dependencies
make install
# or: uv sync
```

## 🎯 Usage

### Interactive Mode (Recommended)

Launch the file explorer interface:

```bash
make run
# or: uv run csv-converter
```

### Navigation

- **📁 folder/**: Enter directories
- **⬆️ .. (Go up)**: Return to parent directory
- **✅/⬜ files**: Toggle file selection
- **🚀 Convert Selected Files**: Convert selected files
- **❌ Cancel**: Exit

### Command-Line Mode

Convert specific files or directories:

```bash
# Single file
make run-cli FILE=path/to/file.xlsx
# or: uv run csv-converter path/to/file.xlsx

# Entire directory
make run-cli FILE=path/to/folder
# or: uv run csv-converter path/to/folder
```

### Makefile Commands

```bash
make help          # Show all commands
make run           # Launch interactive mode
make run-cli FILE=path/to/file.xlsx  # Convert specific file
make install       # Install dependencies
make clean         # Clean virtual environment
```

## 📁 Project Structure

```
csv-converter/
├── csv_converter.py    # Main application script
├── pyproject.toml      # Project configuration and dependencies
├── Makefile           # Build automation commands
├── README.md          # This file
├── files/             # Directory for CSV output
└── .venv/             # Virtual environment (auto-generated)
```

## 🔧 Requirements

- **pandas**: For Excel file processing
- **questionary**: For interactive CLI interface
- **uv**: For fast Python package management

Dependencies are automatically managed via `uv` and defined in `pyproject.toml`.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/your-username/csv-converter/issues) page
2. Create a new issue with detailed information
3. Provide sample files and error messages when possible

---

**Made with ❤️ for easy Excel to CSV conversion**
