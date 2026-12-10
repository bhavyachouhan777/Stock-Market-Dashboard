# Stock Market Dashboard

A desktop stock-market dashboard built with Python and Tkinter. Look up a stock symbol to view its latest daily open, high, low, and closing prices, trading volume, and an interactive historical closing-price chart. The app also displays a USD-to-INR exchange rate.

## Features

- Fetches daily stock data from Alpha Vantage.
- Displays the latest available open, high, low, close, date, and volume.
- Plots daily closing prices with Matplotlib.
- Shows the current USD-to-INR exchange rate.
- Includes an in-app reference list of example stock symbols.

## Requirements

- Python 3.10 or later
- Tkinter (included with most Python installations; on some Linux distributions it must be installed separately)
- An Alpha Vantage API key

## Setup

1. Clone or download this repository and open a terminal in the project directory.
2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv .venv
   ```

   Linux/macOS:

   ```bash
   source .venv/bin/activate
   ```

   Windows PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

3. Install the Python dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Get an API key from [Alpha Vantage](https://www.alphavantage.co/support/#api-key), then set it in your environment.

   Linux/macOS:

   ```bash
   export ALPHAVANTAGE_API_KEY="your_api_key"
   ```

   Windows PowerShell:

   ```powershell
   $env:ALPHAVANTAGE_API_KEY = "your_api_key"
   ```

   Keep your real API key private. Do not commit it to source control.

## Run

```bash
python app.py
```

Enter a supported stock symbol and select **Fetch Data**. Select **View Stock Graph** to display the historical closing-price chart. **View Stock Symbol** opens the built-in list of sample symbols.

Example symbols included in the app: `AAPL`, `MSFT`, `GOOGL`, `AMZN`, `TSLA`, `INFY.BSE`, `TCS.BSE`, `RELIANCE.BSE`, `HDFCBANK.BSE`, and `ICICIBANK.BSE`. Symbol formats and availability depend on Alpha Vantage.

## Data sources and limitations

- Stock prices are provided by Alpha Vantage. API limits and symbol availability depend on your Alpha Vantage plan.
- The USD-to-INR rate is requested from exchangerate.host and requires an internet connection.
- This project is for demonstration and educational purposes only. It is not financial advice.

## Project files

| File | Purpose |
| --- | --- |
| `app.py` | Starts the Tkinter application. |
| `ui.py` | Dashboard interface and chart display. |
| `api_client.py` | Stock and currency API requests. |
| `manual.py` | In-app stock-symbol reference window. |
| `requirements.txt` | Third-party Python dependencies. |

## License

No license has been specified yet. Add a license before allowing others to reuse or distribute this project.
