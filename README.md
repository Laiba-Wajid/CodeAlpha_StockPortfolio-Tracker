<div align="center">

# 📈 Stock Portfolio Tracker

### A Python Console Application for Smart Investment Tracking

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)
![Internship](https://img.shields.io/badge/CodeAlpha-Internship-orange?style=for-the-badge)
![Task](https://img.shields.io/badge/Task-2-purple?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

<br>

> *"Know what you own, and know why you own it."*

</div>

---

## 🚀 About The Project

> A **lightweight console-based Python application** that lets you build your own stock portfolio by entering stock symbols and quantities. It instantly calculates your **total investment value** and gives you the option to export results as `.txt` or `.csv`.

No APIs. No internet. No installations. Just **pure Python**. 🐍

---

## ✨ Features

| Feature | Description |
|---|---|
| 📊 **Portfolio Summary** | Clean formatted table with all your stocks |
| 💰 **Auto Calculator** | Price × Quantity calculated instantly |
| 🏦 **8 Top Stocks** | AAPL, TSLA, GOOGL, MSFT, AMZN, META, NVDA, NFLX |
| 💾 **Export as TXT** | Save portfolio summary as a text file |
| 📁 **Export as CSV** | Save portfolio as CSV — opens directly in Excel |
| ✅ **Input Validation** | Handles wrong stock symbols smartly |
| 🔄 **Multiple Entries** | Add unlimited stocks in one session |

---

## 🧠 Concepts Used

```
✅ Dictionary          →  Stock names & prices stored as key-value pairs
✅ While Loop          →  Keep taking user input until 'done'
✅ Input / Output      →  User interaction via terminal
✅ Basic Arithmetic    →  Price × Quantity = Investment Value
✅ File Handling       →  Save results to .txt and .csv
✅ String Formatting   →  Clean, aligned output using f-strings
```

---

## 📦 Stock Prices (Hardcoded)

| Symbol | Company | Price Per Share |
|:---:|:---:|:---:|
| AAPL | Apple Inc. | $180 |
| TSLA | Tesla Inc. | $250 |
| GOOGL | Alphabet (Google) | $140 |
| MSFT | Microsoft | $420 |
| AMZN | Amazon | $185 |
| META | Meta Platforms | $510 |
| NVDA | NVIDIA | $875 |
| NFLX | Netflix | $620 |

---

## 📁 Project Structure

```
CodeAlpha_StockPortfolioTracker/
│
├── 📄 stock_portfolio_tracker.py   ← Main Python Script
├── 📄 README.md                    ← Project Documentation
├── 📄 portfolio.txt                ← Generated after saving (TXT)
└── 📄 portfolio.csv                ← Generated after saving (CSV)
```

---

## ▶️ How To Run

**Step 1 — Check Python is installed:**
```bash
python --version
```

**Step 2 — Run the script:**
```bash
python stock_portfolio_tracker.py
```

---

## 🖥️ Sample Output

```
==============================
   STOCK PORTFOLIO TRACKER
==============================
Available Stocks: ['AAPL', 'TSLA', 'GOOGL', 'MSFT', 'AMZN', 'META', 'NVDA', 'NFLX']

Enter stock name (or 'done' to finish): AAPL
  Enter quantity for AAPL: 10

Enter stock name (or 'done' to finish): NVDA
  Enter quantity for NVDA: 2

Enter stock name (or 'done' to finish): done

==============================
       YOUR PORTFOLIO
==============================
  AAPL     x10    @ $180    = $1800
  NVDA     x2     @ $875    = $1750
------------------------------
  TOTAL INVESTMENT  = $3550
==============================
```

---

## 🛠️ Requirements

```
✅ Python 3.x
✅ No external libraries required
✅ Works on Windows, Mac & Linux
```

---

## 🏢 About CodeAlpha

**CodeAlpha** is an internship platform that provides real-world hands-on experience to students in domains like Python, Web Development, Data Science, and more.

🔗 [Visit CodeAlpha](https://www.codealpha.tech)

---

## 👩‍💻 Author

**Laiba Wajid**
