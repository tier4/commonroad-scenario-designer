# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

CommonRoad Scenario Designer is a toolbox for map conversion and scenario creation for autonomous vehicles. It provides converters between various map formats (OpenDRIVE, Lanelet2, OSM, SUMO) and the CommonRoad format, along with a comprehensive GUI for map manipulation.

## Development Setup and Commands

### Environment Management

This project uses Poetry for dependency management. Python 3.10-3.13 are supported.

```bash
# Install dependencies (for development)
poetry install --with tests,docs,tutorials

# Activate virtual environment
poetry shell

# Install only core dependencies (for users)
pip install commonroad-scenario-designer
```

### Testing

```bash
# Run all tests
pytest

# Run specific test module
pytest tests/map_conversion/

# Run with coverage
coverage run -m pytest
coverage report
```

### Code Quality

```bash
# Run linter/formatter
ruff check .
ruff format .

# Pre-commit hooks (if configured)
pre-commit run --all-files
```

### Documentation

```bash
# Serve documentation locally
mkdocs serve
```

### Running the GUI

```bash
# Via command line (after activating environment)
crdesigner
crdesigner gui

# Via Python script
python crdesigner/ui/gui/start_gui.py
```

## Architecture and Key Components

### Core Modules

- **`crdesigner/map_conversion/`**: Contains converters for different map formats
  - `opendrive/`: OpenDRIVE ↔ CommonRoad conversion
  - `lanelet2/`: Lanelet2 ↔ CommonRoad conversion  
  - `osm2cr/`: OSM → CommonRoad conversion
  - `sumo_map/`: SUMO ↔ CommonRoad conversion
  - `map_conversion_interface.py`: Main API entry point for conversions

- **`crdesigner/ui/gui/`**: Qt6-based graphical user interface
  - `controller/`: MVC controllers for GUI components
  - `view/`: UI views and widgets
  - `model/`: Data models for scenarios
  - `start_gui.py`: GUI entry point

- **`crdesigner/verification_repairing/`**: Map verification and automatic repair
  - `verification/`: HOL-based formal verification
  - `repairing/`: Automatic map repair algorithms
  - `partitioning/`: Map partitioning for efficient processing

- **`crdesigner/common/`**: Shared utilities
  - `config/`: Configuration classes for each converter
  - `file_reader.py`, `file_writer.py`: I/O utilities

### Command Line Interface

The project provides a CLI via Typer:
- Main entry: `crdesigner/ui/command_line.py`
- Commands: `crlanelet2`, `lanelet2cr`, `odrcr`, `osmcr`, `sumocr`, `odrlanelet2`, `gui`

### Map Conversion Flow

1. Input files are parsed using format-specific parsers
2. Internal representation is created (graph-based for OSM, network-based for OpenDRIVE)
3. Conversion to CommonRoad format with estimation of missing information
4. Optional verification and repair of resulting map
5. Output to desired format

### Configuration System

Each converter has its own configuration class in `crdesigner/common/config/`:
- `general_config.py`: General settings
- `opendrive_config.py`: OpenDRIVE-specific settings
- `lanelet2_config.py`: Lanelet2-specific settings
- `osm_config.py`: OSM-specific settings
- `sumo_config.py`: SUMO-specific settings

### Testing Structure

Tests mirror the source structure in `tests/`:
- Unit tests for individual converters
- Integration tests for conversion pipelines
- GUI tests using pytest-qt
- Test maps in `tests/map_conversion/test_maps/`

## Important Notes

- The project is Linux-only (no Windows/macOS support)
- GUI works best at 16:9 aspect ratio with 100% scaling
- OSM conversions involve estimation of lane geometry - manual editing via GUI is often needed
- Map verification uses Higher-Order Logic (HOL) formalization
- Detailed conversion logs help debug issues