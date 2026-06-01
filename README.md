# Simplified Binance Futures Trading Bot CLI

A structured Python command-line interface (CLI) application built to place Market and Limit orders securely on the Binance Futures Testnet (USDT-M). This project separates terminal interface components, local input validation rules, and network communication layers while maintaining automated audit logging.

## Features
- **Binance Futures Testnet Integration:** Safely routes orders to the derivatives paper-trading engine without real asset exposure.
- **Order Architectures Supported:** Executes both `BUY` and `SELL` sides for `MARKET` and `LIMIT` order categories.
- **Defensive Data Validation:** Screens commands locally to block improper symbols, formats, or missing data attributes before establishing connection pipelines.
- **Structural Logging Execution:** Maintains a dedicated file-based logging sequence tracking outbound request bodies, incoming API response structures, and exceptions.

---

## Project Structure
```text
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py          # Secure environmental loading & API authentication initialization
│   ├── logging_config.py  # File handler logger configuration for persistent execution records
│   ├── orders.py          # Trade transmission execution handlers and server error traps
│   └── validators.py      # Pre-flight input defensive validation framework
├── .env                   # Local hidden configuration variables (ignored by Git)
├── .gitignore             # Git exclusion architecture definitions
├── bot.log                # Execution tracking history file (automatically generated)
├── cli.py                 # Primary terminal interactive interface conductor
└── requirements.txt       # Unified library dependencies manifest