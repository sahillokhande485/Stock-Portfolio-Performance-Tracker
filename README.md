# Stock Portfolio Performance Tracker

A Python-based console application that helps users manage stock portfolio records and track investment performance. The application calculates investment value, current portfolio value, profit/loss, and return percentage.

## Project Overview

The Stock Portfolio Performance Tracker is developed using Python. It allows users to add, view, update, and delete stock records. It also provides a portfolio summary and exports calculated performance reports into CSV files.

**Note:** Stock prices are entered manually. Live stock market data is not currently supported.

## Features

- **Add Stock:** Add stock ticker, buying price, current price, and quantity.
- **View Portfolio:** Display all stock records in a formatted table.
- **Portfolio Summary:** Calculate total investment, current value, profit/loss, and overall return.
- **Delete Stock:** Remove a stock from the portfolio.
- **Update Stock Price:** Update the current price of an existing stock.
- **CSV Data Storage:** Automatically save and load portfolio records.
- **Export Portfolio Report:** Export calculated stock performance into a CSV report.
- **Input Validation:** Validate ticker, price, and quantity inputs.

## Technologies Used

- Python
- CSV Module
- Git and GitHub

## Project Structure

```text
Stock-Portfolio-Tracker/
│
├── main.py
├── portfolio.py
├── calculations.py
├── validation.py
├── csv_handler.py
├── transactions.csv
├── README.md
└── .gitignore
```

The generated `portfolio_report.csv` is ignored by Git.

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/sahillokhande485/Stock-Portfolio-Performance-Tracker.git
```

### 2. Open the project folder

```bash
cd Stock-Portfolio-Performance-Tracker
```

### 3. Run the application

```bash
python main.py
```

## Calculation Formulas

**1. Total Investment**

Investment = Buying Price × Quantity

**2. Current Value**

Current Value = Current Price × Quantity

**3. Profit or Loss**

Profit/Loss = Current Value − Investment

**4. Return Percentage**

Return % = (Profit/Loss ÷ Investment) × 100

## Data Storage

The application uses CSV files:

- `transactions.csv` stores stock portfolio records.
- `portfolio_report.csv` stores calculated performance reports.

## Future Enhancements

- Live stock market price integration.
- Graphical user interface.
- Portfolio performance charts.
- Database integration.
- Improved reporting and analytics.

## Internship Information

**Internship:** DATHEON Python Internship  
**Task:** Task 2 – Stock Portfolio Performance Tracker  
**Language:** Python

## Author

**Sahil Lokhande**

GitHub: https://github.com/sahillokhande485

---

*Developed as part of the DATHEON Python Internship.*
