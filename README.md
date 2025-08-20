# kite-price-monitor

A minimal skeleton for monitoring stock prices using the Zerodha Kite API.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and provide your credentials.
3. Copy `config/watchlist.example.yaml` to `config/watchlist.yaml` and adjust the symbols.

## Usage

Run the monitoring loop:
```bash
python -m src.monitor
```
