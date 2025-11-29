from flask import Flask, jsonify, request
from flask_cors import CORS
import random
from datetime import datetime, timedelta

app = Flask(__name__)
CORS(app)

# Mock data for testing without yfinance
def generate_mock_data(ticker):
    """Generate mock stock data for testing"""
    # Realistic current prices (as of Nov 2025) in USD
    base_prices = {
        'AAPL': 189.95,    # Apple Inc.
        'TSLA': 242.84,    # Tesla, Inc.
        'GOOGL': 140.93,   # Alphabet Inc.
        'MSFT': 378.91,    # Microsoft Corporation
        'AMZN': 151.94,    # Amazon.com, Inc.
        'NVDA': 495.22,    # NVIDIA Corporation
        'META': 338.07     # Meta Platforms, Inc.
    }

    target_price = base_prices.get(ticker, 100.00)

    # Generate 2 years of historical data with mean reversion
    historical_data = []

    # Start price 2 years ago (typically 60-80% of current for growth stocks)
    start_price = target_price * 0.65

    random.seed(hash(ticker))  # Consistent data for same ticker

    for i in range(730):  # 2 years = ~730 days
        date = (datetime.now() - timedelta(days=730-i)).strftime('%Y-%m-%d')

        # Calculate progress toward target (mean reversion)
        progress = i / 730.0
        expected_price = start_price + (target_price - start_price) * progress

        # Add realistic daily volatility (±1.5%)
        daily_noise = random.uniform(-0.015, 0.015)

        if i == 0:
            price = start_price
        else:
            # Blend expected price with random walk
            prev_price = historical_data[-1]['close']
            price = prev_price * (1 + daily_noise) * 0.7 + expected_price * 0.3

        historical_data.append({
            'date': date,
            'close': round(price, 2)
        })

    # Force last price to be close to target
    historical_data[-1]['close'] = round(target_price, 2)
    current_price = target_price
    previous_price = historical_data[-2]['close']
    price_change = current_price - previous_price
    price_change_percent = (price_change / previous_price) * 100

    # Calculate statistics
    recent_prices = [d['close'] for d in historical_data[-365:]]
    all_prices = [d['close'] for d in historical_data]

    stats = {
        'current_price': current_price,
        'price_change': round(price_change, 2),
        'price_change_percent': round(price_change_percent, 2),
        'week_52_high': round(max(recent_prices), 2),
        'week_52_low': round(min(recent_prices), 2),
        'average_2yr': round(sum(all_prices) / len(all_prices), 2)
    }

    # Simple linear trend for predictions
    recent_trend = (current_price - all_prices[0]) / len(all_prices)

    predictions = {
        'tomorrow': {
            'price': round(current_price + recent_trend * 1, 2),
            'change_percent': round((recent_trend * 1 / current_price) * 100, 2)
        },
        'next_week': {
            'price': round(current_price + recent_trend * 7, 2),
            'change_percent': round((recent_trend * 7 / current_price) * 100, 2)
        },
        'next_month': {
            'price': round(current_price + recent_trend * 30, 2),
            'change_percent': round((recent_trend * 30 / current_price) * 100, 2)
        }
    }

    company_names = {
        'AAPL': 'Apple Inc.',
        'TSLA': 'Tesla, Inc.',
        'GOOGL': 'Alphabet Inc.',
        'MSFT': 'Microsoft Corporation',
        'AMZN': 'Amazon.com, Inc.',
        'NVDA': 'NVIDIA Corporation',
        'META': 'Meta Platforms, Inc.'
    }

    return {
        'ticker': ticker,
        'company_name': company_names.get(ticker, f'{ticker} Corporation'),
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

@app.route('/api/stock/<ticker>', methods=['GET'])
def get_stock(ticker):
    """Main API endpoint to get stock data and predictions"""
    ticker = ticker.strip().upper()

    # Validate ticker format
    import re
    if not re.match(r'^[A-Z]{1,5}$', ticker):
        return jsonify({
            'error': 'Invalid ticker format',
            'message': f'"{ticker}" is not a valid stock ticker. Please use 1-5 uppercase letters (e.g., AAPL, TSLA, GOOGL)'
        }), 400

    # For now, only support specific tickers
    supported_tickers = ['AAPL', 'TSLA', 'GOOGL', 'MSFT', 'AMZN', 'NVDA', 'META']
    if ticker not in supported_tickers:
        return jsonify({
            'error': 'Stock not found',
            'message': f'"{ticker}" data not available. Try: {", ".join(supported_tickers)}'
        }), 404

    data = generate_mock_data(ticker)
    return jsonify(data)

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

if __name__ == '__main__':
    print("=" * 60)
    print("StockBuy Backend Server (Mock Data Mode)")
    print("=" * 60)
    print(f"Server running on: http://localhost:5000")
    print(f"Health check: http://localhost:5000/api/health")
    print(f"Example API: http://localhost:5000/api/stock/AAPL")
    print("=" * 60)
    app.run(debug=True, port=5000)
