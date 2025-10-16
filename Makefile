# Makefile for CSV Converter

.PHONY: run run-cli install help clean

# Default target
help:
	@echo "CSV Converter - Available commands:"
	@echo "  run       - Run the interactive CSV converter"
	@echo "  run-cli   - Run with a specific file (usage: make run-cli FILE=path/to/file.xlsx)"
	@echo "  install   - Install dependencies using uv"
	@echo "  clean     - Remove virtual environment and cache"
	@echo "  help      - Show this help message"

# Run the interactive CSV converter
run:
	uv run csv-converter

# Run with a specific file
run-cli:
	@if [ -z "$(FILE)" ]; then \
		echo "Error: Please specify a file using FILE=path/to/file.xlsx"; \
		echo "Usage: make run-cli FILE=path/to/file.xlsx"; \
		exit 1; \
	fi; \
	uv run csv-converter "$(FILE)"

# Install dependencies
install:
	uv sync

# Clean up
clean:
	rm -rf .venv
	uv cache clean
