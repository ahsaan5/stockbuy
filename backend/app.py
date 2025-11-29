from flask import Flask, jsonify, request
from flask_cors import CORS
import yfinance as yf
import numpy as np
from sklearn.linear_model import LinearRegression
from datetime import datetime, timedelta
from functools import lru_cache
import re

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication

# In-memory cache with TTL (1 hour)
CACHE_TTL = 3600  # seconds
cache = {}

def validate_ticker(ticker):
    """Validate ticker format (1-5 uppercase letters)"""
    if not ticker or not isinstance(ticker, str):
        return False
    ticker = ticker.strip().upper()
    return bool(re.match(r'^[A-Z]{1,5}$', ticker))

def get_cached_data(ticker):
    """Get data from cache if available and not expired"""
    if ticker in cache:
        data, timestamp = cache[ticker]
        if datetime.now().timestamp() - timestamp < CACHE_TTL:
            return data
        else:
            del cache[ticker]  # Remove expired cache
    return None

def set_cached_data(ticker, data):
    """Store data in cache with timestamp"""
    cache[ticker] = (data, datetime.now().timestamp())

def fetch_stock_data(ticker):
    """Fetch 2 years of historical stock data"""
    try:
        stock = yf.Ticker(ticker)

        # Get 2 years of historical data
        end_date = datetime.now()
        start_date = end_date - timedelta(days=730)  # 2 years

        hist = stock.history(start=start_date, end=end_date)

        if hist.empty:
            return None

        # Get stock info
        info = stock.info
        company_name = info.get('longName', ticker)

        return {
            'history': hist,
            'company_name': company_name,
            'info': info
        }
    except Exception as e:
        print(f"Error fetching data for {ticker}: {str(e)}")
        return None

def calculate_statistics(hist):
    """Calculate key statistics from historical data"""
    current_price = float(hist['Close'].iloc[-1])

    # 52-week high/low
    # Make datetime timezone-aware to match yfinance data
    one_year_ago = hist.index[-1] - timedelta(days=365)
    recent_hist = hist[hist.index >= one_year_ago]
    week_52_high = float(recent_hist['High'].max())
    week_52_low = float(recent_hist['Low'].min())

    # 2-year average
    average_2yr = float(hist['Close'].mean())

    # Calculate price change
    previous_close = float(hist['Close'].iloc[-2])
    price_change = current_price - previous_close
    price_change_percent = (price_change / previous_close) * 100

    return {
        'current_price': round(current_price, 2),
        'price_change': round(price_change, 2),
        'price_change_percent': round(price_change_percent, 2),
        'week_52_high': round(week_52_high, 2),
        'week_52_low': round(week_52_low, 2),
        'average_2yr': round(average_2yr, 2)
    }

def predict_prices(hist):
    """Use linear regression to predict future prices"""
    # Prepare data for linear regression
    closes = hist['Close'].values
    days = np.arange(len(closes)).reshape(-1, 1)

    # Train linear regression model
    model = LinearRegression()
    model.fit(days, closes)

    # Predict future prices
    last_day = len(closes)

    # Tomorrow (1 day)
    tomorrow_price = float(model.predict([[last_day]])[0])

    # Next week (7 days)
    next_week_price = float(model.predict([[last_day + 7]])[0])

    # Next month (30 days)
    next_month_price = float(model.predict([[last_day + 30]])[0])

    current_price = float(closes[-1])

    return {
        'tomorrow': {
            'price': round(tomorrow_price, 2),
            'change_percent': round(((tomorrow_price - current_price) / current_price) * 100, 2)
        },
        'next_week': {
            'price': round(next_week_price, 2),
            'change_percent': round(((next_week_price - current_price) / current_price) * 100, 2)
        },
        'next_month': {
            'price': round(next_month_price, 2),
            'change_percent': round(((next_month_price - current_price) / current_price) * 100, 2)
        }
    }

def format_historical_data(hist):
    """Format historical data for frontend"""
    historical_data = []
    for date, row in hist.iterrows():
        historical_data.append({
            'date': date.strftime('%Y-%m-%d'),
            'close': round(float(row['Close']), 2)
        })
    return historical_data

@app.route('/api/stock/<ticker>', methods=['GET'])
def get_stock(ticker):
    """Main API endpoint to get stock data and predictions"""

    # Validate ticker
    ticker = ticker.strip().upper()
    if not validate_ticker(ticker):
        return jsonify({
            'error': 'Invalid ticker format',
            'message': f'"{ticker}" is not a valid stock ticker. Please use 1-5 uppercase letters (e.g., AAPL, TSLA, GOOGL)'
        }), 400

    # Check cache first
    cached_data = get_cached_data(ticker)
    if cached_data:
        return jsonify(cached_data)

    # Fetch stock data
    stock_data = fetch_stock_data(ticker)

    if not stock_data:
        return jsonify({
            'error': 'Stock not found',
            'message': f'"{ticker}" could not be found. Please verify the ticker symbol.'
        }), 404

    hist = stock_data['history']

    # Calculate statistics
    stats = calculate_statistics(hist)

    # Predict prices
    predictions = predict_prices(hist)

    # Format historical data
    historical_data = format_historical_data(hist)

    # Build response
    response = {
        'ticker': ticker,
        'company_name': stock_data['company_name'],
        'current_price': stats['current_price'],
        'price_change': stats['price_change'],
        'price_change_percent': stats['price_change_percent'],
        'currency': 'USD',
        'historical_data': historical_data,
        'predictions': predictions,
        'statistics': {
            'week_52_high': stats['week_52_high'],
            'week_52_low': stats['week_52_low'],
            'average_2yr': stats['average_2yr']
        },
        'last_updated': datetime.now().isoformat()
    }

    # Cache the response
    set_cached_data(ticker, response)

    return jsonify(response)

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
