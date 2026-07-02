# Simplified Trading Bot (Bybit Testnet - USDT Perpetuals)

A robust, CLI-based Python trading bot that interacts with the Bybit Testnet. It supports both `Market` and `Limit` orders on USDT Perpetuals (Linear), utilizing the official `pybit` SDK and `Typer` / `Rich` for a clean CLI experience.

## Design Decision: Bybit vs Binance
Initially considered for Binance Futures, this bot was explicitly engineered for the **Bybit Testnet** to bypass Binance's recent mandatory KYC (Know Your Customer) walls. Binance currently requires linking government-issued ID (such as PAN/Aadhaar via DigiLocker) just to generate Testnet API keys. Bybit provides a completely frictionless, zero-KYC testing environment that allows for rigorous, production-level API evaluation without forcing developers or reviewers to compromise their personal data security.

## Features
- Connects directly to the Bybit Testnet (`https://api-testnet.bybit.com`).
- Includes a `--mock` mode to safely test the bot's logic and UI locally without hitting the API.
- Validates user input (symbol format, positive quantities, required price for limit orders).
- Prompts for confirmation before executing trades with a beautiful CLI.
- Logs events, API calls, and exceptions to both the console and a file (`bot.log`).
- Clean, modular architecture.

## Setup Instructions

### 1. Set Up a Virtual Environment
```bash
python -m venv venv

# On Windows:
.\venv\Scripts\activate

# On Linux/macOS:
source venv/bin/activate
```

### 2. Install Requirements
```bash
pip install -r requirements.txt
```

### 3. (Optional) Get Bybit Testnet API Keys
If you want to run the bot "live" on the testnet instead of in Mock mode:
1. Go to the [Bybit Testnet](https://testnet.bybit.com/).
2. Create an account or log in (No Identity Verification required for Testnet).
3. Navigate to **API Management** (usually under your profile icon in the top right).
4. Create a new "System-generated API Key". Give it permissions for "Contracts" / "Orders" (Read-Write).
5. Set the generated API Key and Secret Key as environment variables on your system:

**Windows (PowerShell):**
```powershell
$env:API_KEY="your_api_key_here"
$env:API_SECRET="your_api_secret_here"
```

**Linux/macOS:**
```bash
export API_KEY="your_api_key_here"
export API_SECRET="your_api_secret_here"
```

## Running the Bot

The bot features an interactive CLI that will display an order summary and ask for your final confirmation (`y/n`) before executing any trade.

### Option A: Run in MOCK Mode (Recommended for testing without API keys)
Adding the `--mock` flag completely disconnects the bot from the internet and simulates a successful trade.

**Market Order (Mock):**
```bash
python cli.py --symbol BTCUSDT --side Buy --type Market --quantity 0.001 --mock
```

**Limit Order (Mock):**
```bash
python cli.py --symbol BTCUSDT --side Sell --type Limit --quantity 0.001 --price 90000 --mock
```

### Option B: Run LIVE on the Testnet
Once your environment variables (`API_KEY` and `API_SECRET`) are set, you can run the bot normally to hit the live Bybit Testnet servers.

**Market Order (Live Testnet):**
```bash
python cli.py --symbol BTCUSDT --side Buy --type Market --quantity 0.001
```

**Limit Order (Live Testnet):**
```bash
python cli.py --symbol BTCUSDT --side Sell --type Limit --quantity 0.001 --price 90000
```

## Logs
Check `bot.log` in the root directory for a detailed, timestamped history of API requests, simulated executions, and any potential network/validation errors.
