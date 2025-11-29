# StockBuy MVP - Minimum Viable Product

## The Magic Moment
User types a stock ticker → sees a beautiful chart with historical data → gets an instant price prediction. Simple, fast, delightful.

## MVP Core Features

### 1. Single Input, Instant Results
**User Experience:**
- One search box: "Enter stock ticker (e.g., AAPL)"
- Press Enter or click Search
- Instantly see results

**Backend:**
- Accept stock ticker only (not company names - keep it simple)
- Validate ticker format (1-5 uppercase letters)
- Fetch data from a free API (Yahoo Finance via `yfinance` library)

### 2. Beautiful Data Visualization
**What Users See:**
- Clean, interactive chart showing 2 years of closing prices
- Current stock price prominently displayed
- Simple line chart (no candlesticks for MVP)
- Smooth animations when chart loads

**Backend:**
- Fetch daily closing prices for past 2 years
- Return data in JSON format for charting
- Cache data for 1 hour to reduce API calls

### 3. Simple Price Prediction (The Magic)
**Prediction Display:**
- Show 3 predictions clearly:
  - **Tomorrow**: Predicted closing price
  - **Next Week**: Predicted price 7 days out
  - **Next Month**: Predicted price 30 days out
- Show percentage change for each prediction
- Use color coding: green for up, red for down

**Backend Algorithm (Keep It Simple):**
- Use **Linear Regression** on the 2-year historical data
- Calculate trend line and project forward
- Alternative: **Simple Moving Average** with trend analysis
- No complex ML models for MVP - focus on speed and reliability

**Why This Works:**
- Fast to compute (milliseconds)
- Deterministic and explainable
- Good enough to show value
- Can be enhanced later with more sophisticated models

### 4. Key Statistics
**Display 4 Key Metrics:**
- Current Price
- 52-Week High
- 52-Week Low
- 2-Year Average Price

**Backend:**
- Simple calculations from historical data
- No external API calls needed

### 5. Prominent Disclaimer
**Always Visible:**
- "⚠️ For educational purposes only. Not financial advice."
- Placed at bottom of results
- Clear, readable, cannot be missed

## Technical Stack (Recommended)

### Frontend
- **Framework**: React (or vanilla JavaScript for ultra-simple)
- **Charting**: Chart.js or Recharts (lightweight, good defaults)
- **Styling**: Tailwind CSS or simple CSS
- **Deployment**: Vercel or Netlify (free tier)

### Backend
- **Language**: Python (Flask or FastAPI)
- **Data Source**: `yfinance` library (free, no API key needed)
- **Prediction**: `scikit-learn` for linear regression
- **Caching**: Simple in-memory cache or Redis
- **Deployment**: Railway, Render, or Heroku (free tier)

### Alternative: Simpler Stack
- **Frontend**: HTML + JavaScript + Chart.js
- **Backend**: Python Flask (minimal API)
- Single-file backend to start

## MVP User Flow

1. User lands on homepage
2. Sees search box with placeholder "Try AAPL, TSLA, or MSFT"
3. Types ticker and hits Enter
4. Loading spinner (1-2 seconds)
5. Page displays:
   - Stock name and current price at top
   - Historical chart (2 years)
   - Prediction cards (Tomorrow, Week, Month)
   - Key statistics below
   - Disclaimer at bottom
6. User can search another stock (search box stays visible)

## What's NOT in MVP

### Features to Skip (Add Later)
- ❌ Company name search (only tickers for now)
- ❌ Autocomplete suggestions
- ❌ User accounts or saved searches
- ❌ Multiple stock comparison
- ❌ Candlestick charts
- ❌ Volume data
- ❌ News integration
- ❌ Advanced ML models
- ❌ Real-time updates
- ❌ Mobile app
- ❌ Export features

### Why Skip These?
- Focus on core value: ticker → prediction
- Ship faster, learn from users
- Validate the concept first
- Can add incrementally

## Success Criteria for MVP

### Must Have (Non-Negotiable)
- ✅ Works for major stock tickers (S&P 500)
- ✅ Loads results in under 3 seconds
- ✅ Chart renders correctly on desktop and mobile
- ✅ Predictions display clearly
- ✅ No crashes on invalid input
- ✅ Disclaimer is visible

### Nice to Have (If Time Permits)
- Recent searches display
- Loading states and error messages
- Responsive design polish
- Chart tooltips on hover

## Implementation Priority

### Phase 1: Backend Core (Day 1)
1. Simple Flask/FastAPI server
2. Endpoint: `GET /api/stock/{ticker}`
3. Fetch 2 years of data using `yfinance`
4. Calculate basic statistics
5. Implement linear regression prediction
6. Return JSON response

### Phase 2: Frontend Core (Day 1-2)
1. HTML structure with search input
2. Fetch data from backend
3. Display current price and stats
4. Render chart with Chart.js
5. Display predictions

### Phase 3: Polish (Day 2-3)
1. Add loading states
2. Error handling (invalid ticker, API failures)
3. Responsive design
4. Smooth animations
5. Deploy to production

## Example API Response Structure

```json
{
  "ticker": "AAPL",
  "company_name": "Apple Inc.",
  "current_price": 178.45,
  "currency": "USD",
  "historical_data": [
    {"date": "2023-11-22", "close": 165.30},
    {"date": "2023-11-23", "close": 166.45},
    ...
  ],
  "predictions": {
    "tomorrow": {
      "price": 179.20,
      "change_percent": 0.42
    },
    "next_week": {
      "price": 182.50,
      "change_percent": 2.27
    },
    "next_month": {
      "price": 188.90,
      "change_percent": 5.85
    }
  },
  "statistics": {
    "week_52_high": 198.23,
    "week_52_low": 164.08,
    "average_2yr": 172.50
  },
  "last_updated": "2025-11-22T10:30:00Z"
}
```

## The Magic Formula

**Simple + Fast + Beautiful = Magical**

- **Simple**: One input, clear output
- **Fast**: Results in seconds, not minutes
- **Beautiful**: Clean design, smooth charts, clear predictions

Users don't need complexity. They need:
1. Quick answer to "What will this stock do?"
2. Visual confidence in the data
3. Easy to understand predictions

This MVP delivers exactly that.

## Estimated Timeline
- **Setup**: 1-2 hours
- **Backend**: 4-6 hours
- **Frontend**: 6-8 hours
- **Testing & Polish**: 2-4 hours
- **Total**: 1-2 days for a working MVP

## Next Steps After MVP
Once MVP is live and getting feedback:
1. Add autocomplete for tickers
2. Improve prediction algorithm
3. Add more visualization options
4. Implement user accounts
5. Add stock comparison feature
6. Mobile optimization
7. Performance improvements

But first: Ship the MVP and see if people find it useful.
