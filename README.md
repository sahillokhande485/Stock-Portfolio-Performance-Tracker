# 📊 Stock Portfolio Performance Tracker

A Python-based console application developed to manage stock portfolio records and calculate investment performance using an S&P 500 company dataset.

## 📌 Project Overview

The **Stock Portfolio Performance Tracker** helps users maintain and monitor stock investments.

Users can add stocks, view portfolio performance, update stock prices, delete records, calculate overall and sector-wise summaries, and export detailed reports in CSV format.

**Important:** Stock prices are entered manually. Live stock market price integration is not currently supported. The S&P 500 dataset is used for ticker validation and company information.

## ✨ Features

- **Add Stock:** Add a stock using its ticker, buying price, current price, and quantity.
- **S&P 500 Validation:** Validate stock symbols against the S&P 500 company dataset.
- **Company Information:** Display company name, sector, industry, headquarters, and exchange.
- **View Portfolio:** Display stock records and calculated performance in a formatted table.
- **Portfolio Summary:** Calculate total investment, current value, profit/loss, and overall return.
- **Sector-wise Summary:** Group investments and performance by company sector.
- **Delete Stock:** Remove stock records from the portfolio.
- **Update Stock Price:** Update the current price of an existing stock.
- **Automatic Data Storage:** Save portfolio records using CSV files.
- **Load Saved Data:** Restore portfolio records when restarting the application.
- **Export Portfolio Report:** Generate a detailed CSV report.
- **Input Validation:** Validate ticker symbols, prices, and quantities.

## 🖥️ Project Screenshots

### 1. Main Menu
![Main Menu](screenshots/main-menu.png)

### 2. View Portfolio
![Portfolio Table](screenshots/portfolio.png)

### 3. Portfolio Summary
![Portfolio Summary](screenshots/summary.png)

### 4. Exported CSV Report
![CSV Report](screenshots/report.png)

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Application development |
| CSV Module | Data storage and report generation |
| S&P 500 Dataset | Company information and ticker validation |
| Git | Version control |
| GitHub | Source code hosting |
| VS Code | Code editor |

## 📁 Project Structure

```text
Stock-Portfolio-Tracker/
│
├── screenshots/
│   ├── main-menu.png
│   ├── portfolio.png
│   ├── summary.png
│   └── report.png
│
├── main.py
├── portfolio.py
├── calculations.py
├── validation.py
├── csv_handler.py
├── transactions.csv
├── sp500_stocks.csv
├── portfolio_summary.csv
├── README.md
└── .gitignore
```

### File Descriptions

| File | Description |
|---|---|
| `main.py` | Main application and menu |
| `portfolio.py` | Portfolio management and summary functions |
| `calculations.py` | Investment and performance calculations |
| `validation.py` | Ticker, price, and quantity validation |
| `csv_handler.py` | CSV saving, loading, and report export |
| `transactions.csv` | Stores portfolio records |
| `sp500_stocks.csv` | S&P 500 company information dataset |
| `portfolio_summary.csv` | Exported portfolio performance report |
| `README.md` | Project documentation |
| `screenshots/` | Application screenshots |

## ⚙️ Installation and Execution

### Prerequisites

- Python 3.x
- Visual Studio Code or another Python-supported editor
- Git (optional, for cloning the repository)

### Step 1: Clone the Repository

```bash
git clone https://github.com/sahillokhande485/Stock-Portfolio-Performance-Tracker.git
```

### Step 2: Open the Project Folder

```bash
cd Stock-Portfolio-Performance-Tracker
```

### Step 3: Run the Application

```bash
python main.py
```

## 📋 Application Menu

The application provides seven options:

```text
========== STOCK PORTFOLIO TRACKER ==========

1. Add Stock
2. View Portfolio
3. Portfolio Summary
4. Exit
5. Delete Stock
6. Update Stock Price
7. Export Portfolio Report

=============================================
```

## 🧮 Calculation Formulas

### 1. Total Investment

Investment = Buying Price × Quantity

### 2. Current Value

Current Value = Current Price × Quantity

### 3. Profit or Loss

Profit/Loss = Current Value − Investment

### 4. Return Percentage

Return % = (Profit/Loss ÷ Investment) × 100

### 5. Overall Portfolio Return

Overall Return % = (Total Profit/Loss ÷ Total Investment) × 100

## 📂 Data Storage and Export

The application uses CSV files for storing and exporting information.

**1. transactions.csv**

Stores:
- Stock ticker
- Buying price
- Current price
- Quantity

**2. sp500_stocks.csv**

Contains:
- Stock symbol
- Company name
- GICS sector
- Industry
- Headquarters location
- Exchange

**3. portfolio_summary.csv**

Generated when the user selects the export option. Stores:
- Stock ticker
- Company name
- Sector
- Buying price
- Current price
- Quantity
- Total investment
- Current value
- Profit/loss
- Return percentage

## 🚀 Future Enhancements

- Live stock market price integration.
- Graphical User Interface (GUI).
- Portfolio performance charts and graphs.
- Database integration using SQLite or MySQL.
- Advanced investment analytics.
- PDF report generation.

## 🎓 Internship Information

| Details | Information |
|---|---|
| Internship | DATHEON Python Internship |
| Task Number | Task 2 |
| Project Title | Stock Portfolio Performance Tracker |
| Programming Language | Python |
| Project Type | Console-Based Application |

## 👨‍💻 Author

**Sahil Lokhande**

GitHub: [sahillokhande485](https://github.com/sahillokhande485)

Project Repository: [Stock Portfolio Performance Tracker](https://github.com/sahillokhande485/Stock-Portfolio-Performance-Tracker)

---

*Developed as part of the DATHEON Python Internship.*