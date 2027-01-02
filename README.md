
# StockPilot 📈

### Python-Based Multi-Customer Stock Portfolio Tracker

StockPilot is a Python-based stock portfolio tracking application designed to manage multiple customers and their stock holdings. It calculates individual stock profit/loss, customer portfolio performance, and overall investment returns.

---

## 🚀 Project Progress

- [x] Phase 1 – Basic Portfolio Tracking
- [x] Phase 2 – Input Validation and Error Handling
- [ ] Phase 3 – Data Persistence Using JSON
- [ ] Phase 4 – Portfolio Search and Update Operations
- [ ] Phase 5 – Advanced Portfolio Analytics

---

## Phase 1: Basic Portfolio Tracking

Implemented the fundamental stock portfolio tracking functionalities.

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

Improved application reliability by introducing input validation and exception handling.

### Features
- Customer name validation.
- Removes unnecessary leading and trailing spaces.
- Prevents duplicate customer entries.
- Prevents duplicate stock entries within a customer's portfolio.
- Validates positive stock quantities.
- Validates non-negative purchase prices.
- Validates non-negative current market prices.
- Handles invalid numeric inputs using try-except.
- Handles invalid customer continuation responses.
- Repeatedly requests input until valid values are provided.

---

## 🛠️ Technologies Used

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

## 📂 Project Structure

```text
StockPilot/
│
├── main.py
├── .gitignore
└── README.md
```

---

## ▶️ How to Run

### Prerequisites
- Python 3 installed.
- VS Code or another Python-supported editor.

### Steps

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

---

## 🔮 Future Enhancements

- JSON-based data persistence.
- Search, update, and delete customer portfolios.
- Live stock market price integration.
- Historical portfolio performance tracking.
- Advanced financial analytics.
- Graphical dashboard.
- Database integration.

---

## 👩‍💻 Developer

**Mohithra21**

GitHub: [StockPilot Repository](https://github.com/mohithra21/StockPilot)

---

*StockPilot is an evolving project built incrementally to strengthen Python programming, data structures, validation, exception handling, and software development practices.*
