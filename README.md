# StockBuy - Stock Price Prediction App

A simple, fast stock price prediction application that provides instant predictions based on 2-year historical trends.

## Features

- **Instant Search**: Enter a stock ticker and get results in seconds
- **Beautiful Visualization**: Interactive 2-year price history chart
- **Price Predictions**: AI-powered predictions for tomorrow, next week, and next month
- **Key Statistics**: 52-week high/low and 2-year average price
- **Fast & Smooth**: Optimized for speed with in-memory caching
- **Clean Design**: Professional, mobile-friendly interface

## Tech Stack

### Backend
- Python (Flask)
- yfinance (stock data)
- scikit-learn (linear regression)
- NumPy & Pandas

### Frontend
- HTML/CSS/JavaScript
- Chart.js (data visualization)
- Vanilla JS (no framework overhead)

## Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation & Running

1. **Start the Backend** (in one terminal):
   ```bash
   chmod +x start_backend.sh
   ./start_backend.sh
   ```
   This will:
   - Create a virtual environment
   - Install Python dependencies
   - Start the Flask server on http://localhost:5000

2. **Start the Frontend** (in another terminal):
   ```bash
   chmod +x start_frontend.sh
   ./start_frontend.sh
   ```
   This will start a simple HTTP server on http://localhost:8000

3. **Open the App**:
   Navigate to http://localhost:8000 in your browser

## Usage

1. Enter a stock ticker (e.g., AAPL, TSLA, GOOGL)
2. Click "Search" or press Enter
3. View historical price chart and predictions
4. Try different stocks using the quick access chips

## API Endpoints

### Get Stock Data
```
GET /api/stock/{ticker}
```

**Response:**
```json
{
  "ticker": "AAPL",
  "company_name": "Apple Inc.",
  "current_price": 178.45,
  "price_change": 2.34,
  "price_change_percent": 1.3,
  "currency": "USD",
  "historical_data": [...],
  "predictions": {
    "tomorrow": {"price": 179.20, "change_percent": 0.42},
    "next_week": {"price": 182.50, "change_percent": 2.27},
    "next_month": {"price": 188.90, "change_percent": 5.85}
  },
  "statistics": {
    "week_52_high": 198.23,
    "week_52_low": 164.08,
    "average_2yr": 172.50
  },
  "last_updated": "2025-11-22T10:30:00Z"
}
```

### Health Check
```
GET /api/health
```

## How It Works

1. **Data Fetching**: Uses yfinance to fetch 2 years of historical stock data
2. **Caching**: Data is cached for 1 hour to reduce API calls and improve speed
3. **Prediction**: Linear regression model analyzes trends and predicts future prices
4. **Visualization**: Chart.js renders an interactive, responsive price chart

## Performance

- **Data fetch**: 1-2 seconds (first request)
- **Cached response**: <100ms
- **Prediction calculation**: <50ms
- **Chart rendering**: 300-500ms

## Important Disclaimer

⚠️ **For educational purposes only. Not financial advice.**

Predictions are based solely on historical price trends using linear regression. This app:
- Does NOT account for market news, events, or fundamentals
- Does NOT guarantee accurate predictions
- Should NOT be used as the sole basis for investment decisions

Past performance does not guarantee future results.

## Project Structure

```
stockbuy/
├── backend/
│   ├── app.py              # Flask API server
│   ├── requirements.txt    # Python dependencies
│   └── venv/              # Virtual environment (created on first run)
├── frontend/
│   ├── index.html         # Main HTML file
│   ├── styles.css         # Styling
│   └── app.js            # Frontend logic
├── start_backend.sh       # Backend startup script
├── start_frontend.sh      # Frontend startup script
├── scope.md              # Project scope document
├── mvp.md                # MVP specifications
├── design.md             # UI/UX design document
└── README.md             # This file
```

## Future Enhancements

- Company name search (in addition to tickers)
- Autocomplete suggestions
- Stock comparison feature
- More sophisticated ML models
- User accounts and portfolios
- Real-time price updates
- Export data to CSV/PDF

## Troubleshooting

### Backend won't start
- Ensure Python 3.8+ is installed: `python3 --version`
- Check if port 5000 is available: `lsof -i :5000`
- Install dependencies manually: `pip install -r backend/requirements.txt`

### Frontend won't load
- Check if port 8000 is available: `lsof -i :8000`
- Try a different port: `python3 -m http.server 8080`
- Update API_BASE_URL in `frontend/app.js` if using different ports

### CORS errors
- Ensure flask-cors is installed
- Check that backend is running on localhost:5000
- Clear browser cache and try again

### Stock not found
- Verify the ticker symbol is correct
- Try major tickers like AAPL, TSLA, GOOGL first
- Some tickers may not be available in yfinance

## License

This project is for educational purposes only.

## Contributing

Feel free to fork and improve! Some ideas:
- Add more prediction algorithms
- Improve error handling
- Add unit tests
- Enhance mobile responsiveness
- Add dark mode

---

Built with ❤️ for learning and exploration
