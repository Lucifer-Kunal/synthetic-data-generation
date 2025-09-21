# Synthetic Data Generator

## Overview
The Synthetic Data Generator is a Python application designed to create synthetic datasets based on configurations defined in a JSON file. It allows users to specify the structure of the data, including table definitions, number of rows, and field specifications. The generated data can be output in various formats such as CSV and JSON.

## Features
- Generate synthetic data based on user-defined configurations.
- Support for multiple output formats (CSV, JSON).
- Random seed initialization for reproducibility.
- Modular design with a factory pattern for data generators.

## Installation
To set up the project, clone the repository and install the required dependencies:

```bash
git clone <repository-url>
cd synth-data-generator
pip install -r requirements.txt
```

## Usage
To generate synthetic data, provide a configuration JSON file and run the main script:

```bash
python src/synth_gen.py
```

Ensure that the configuration file is correctly structured according to the specifications outlined in `configs/example_config.json`.

## Configuration
The configuration file should define the tables, including their names, number of rows, and fields. An example configuration file is provided in the `configs` directory.

## Testing
To run the tests for the project with the built-in `unittest` runner and ensure imports work use:

```powershell
# set PYTHONPATH so the `src` package is importable
$env:PYTHONPATH='d:\synthetic\synth-data-generator\src'
python -m unittest discover -v
```

Quick generate example data:

```powershell
$env:PYTHONPATH='d:\synthetic\synth-data-generator\src'
python -c "from src.synth_gen import SyntheticDataGenerator; SyntheticDataGenerator('configs/example_config.json').generate()"
```

## Contribution
Contributions are welcome! Please fork the repository and submit a pull request with your changes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.