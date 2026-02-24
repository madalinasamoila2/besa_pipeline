# Copilot Instructions for BESA Pipeline

## Project Overview
This codebase implements an ETL pipeline for extracting, transforming, and exporting project management data from ClickUp. The workflow is designed to process tasks, subtasks, and related metadata, producing clean dimension and fact tables for further analysis.

## Architecture & Data Flow
- **API Layer (`api.py`)**: Handles all ClickUp API requests via `clickup_get`. Implements rate limiting and error handling.
- **Extraction (`extract.py`)**: Fetches tasks, subtasks, and details from ClickUp using the API. Key functions: `get_all_tasks`, `get_task_details`, `get_subtasks`, `get_task_texts`, `labor_text_to_table`.
- **Transformation (`transform.py`)**: Cleans and structures raw data into tables. Includes helpers for custom field extraction, address normalization, and table building (e.g., `build_projects_table`, `clean_project_addresses`).
- **Export (`export.py`)**: Exports processed tables to Excel and CSV. Output files are written to `data/raw/` and `data/clean/`.
- **Orchestration (`main.py`)**: Entry point for the pipeline. Coordinates extraction, transformation, and export steps.

## Key Patterns & Conventions
- **Config Centralization**: All ClickUp IDs and tokens are stored in `config.py` for easy updates.
- **DataFrame Usage**: Pandas is used throughout for tabular data manipulation.
- **Custom Field Handling**: Functions in `transform.py` abstract custom field extraction and option mapping.
- **Address Cleaning**: UK postcode extraction and normalization is performed in `clean_project_addresses`.
- **Export Logic**: All exports use `xlsxwriter` for Excel output and standard Pandas methods for CSV.
- **Error Handling**: API errors raise exceptions with detailed messages; rate limiting is enforced after each request.

## Developer Workflows
- **Run Pipeline**: Execute `main.py` to run the full ETL process. Output files are generated in `data/raw/` and `data/clean/`.
- **Notebook Exploration**: Use `explicit_etl.ipynb` for stepwise data extraction and transformation. Uncomment code cells as needed for interactive runs.
- **Add New Fields**: Update `config.py` for new IDs/tokens, and extend transformation logic in `transform.py`.
- **Debugging**: Print statements are used for export confirmation; exceptions are raised for API errors.

## Integration Points
- **ClickUp API**: All data is sourced from ClickUp using the provided token and IDs.
- **Pandas**: Core library for all data manipulation and export.
- **Excel/CSV Output**: Data is exported for downstream analysis or reporting.

## Example Workflow
1. Update IDs/tokens in `config.py` if needed.
2. Run `main.py` to process and export all data.
3. Inspect output files in `data/raw/` and `data/clean/`.
4. For custom analysis, use `explicit_etl.ipynb` to run extraction and transformation steps interactively.

## File Reference
- `api.py`: ClickUp API access
- `config.py`: Centralized config
- `extract.py`: Data extraction
- `transform.py`: Data cleaning/transformation
- `export.py`: Data export
- `main.py`: Pipeline orchestration
- `explicit_etl.ipynb`: Interactive ETL steps
- `data/`: Output directory

---
For questions or unclear patterns, review the referenced files or ask for clarification.
