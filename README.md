# StockPilot 📈

### Python-Based Multi-Customer Stock Portfolio Tracker

StockPilot is a Python-based stock portfolio tracking application designed to manage multiple customers and their stock holdings. It calculates individual stock profit/loss and overall portfolio returns.

---

## Phase 1: Basic Portfolio Tracking

### Features
- Multi-customer portfolio management.
- Add multiple stocks for each customer.
- Store stock quantity, purchase price, and current market price.
- Calculate individual stock investment.
- Calculate individual stock market value.
- Calculate profit and loss for each stock.
- Calculate individual stock return percentage.
- Calculate total customer investment.
- Calculate total customer portfolio market value.
- Calculate overall portfolio profit/loss and return percentage.

---

## Phase 2: Input Validation and Error Handling

### Features
- Customer name validation.
- Remove unnecessary leading and trailing spaces.
- Prevent duplicate customer entries.
- Prevent duplicate stock entries within a customer's portfolio.
- Validate positive stock quantities.
- Validate non-negative purchase prices.
- Validate non-negative current market prices.
- Handle invalid numeric inputs using try-except.
- Handle invalid customer continuation responses.
- Repeatedly request input until valid values are provided.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| Dictionaries | Customer and stock data management |
| Loops | Repeated input and portfolio processing |
| Conditional Statements | Validation and calculations |
| Exception Handling | Handling invalid inputs |
| Git | Version control |
| GitHub | Source code management |

---

## Project Structure

```text
StockPilot/
│
├── main.py
├── .gitignore
└── README.md
```

---

## How to Run

**1. Clone the repository**

```bash
git clone https://github.com/mohithra21/StockPilot.git
```

**2. Navigate to the project directory**

```bash
cd StockPilot
```

**3. Run the application**

```bash
python main.py
```

---

## 📊 Current Limitations

- Customer and stock information is currently stored in memory.
- Data is not retained after the application terminates.
- Stock prices are entered manually.
- No live stock market API integration yet.
- Currently operates through a command-line interface.



