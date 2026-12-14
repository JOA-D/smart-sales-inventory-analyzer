# Smart Sales & Inventory Analyzer

A beginner-friendly Python command-line application for managing products, recording sales, tracking inventory, and reviewing basic business metrics.

## Features

- Add and display products.
- Record sales and automatically deduct sold quantities from stock.
- Persist products and sales in CSV files.
- Review sales history.
- Calculate revenue, units sold, transaction count, average transaction value, and best-selling product.
- Identify products at or below their low-stock threshold.
- Display sales and inventory charts with Matplotlib.

## Requirements

- Python 3.9 or newer
- Matplotlib

## Setup on macOS

1. Unzip the project.
2. Open the project folder in VS Code.
3. Open the integrated terminal.
4. (Recommended) Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

5. Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

6. Run the application:

```bash
python3 main.py
```

The `data` folder and CSV files are created automatically if they do not exist.

## Data files

- `data/products.csv`: product information and current stock.
- `data/sales.csv`: recorded sales transactions.

Do not delete these files if you want to keep your saved data. You can clear the sample data by replacing the CSV contents with their header rows, but make a backup first.

## Seven-part learning series

The source code is organized with section comments to support a seven-part educational series:

1. Project Setup
2. Product Management
3. Sales Tracking
4. Data Storage
5. Sales Analysis
6. Inventory Analysis & Visualization
7. Main Program & Integration

Note: Data Storage is implemented through the load/save functions in Parts 1–3 and is revisited as a separate teaching topic in Part 4.

## Important notes

- This is a local learning project, not a production-ready point-of-sale system.
- It does not include user accounts, taxes, refunds, concurrent users, or database transactions.
- CSV files are intended for a single local user.
