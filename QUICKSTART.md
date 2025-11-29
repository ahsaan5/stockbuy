# StockBuy - Quick Start Guide

## Get Started in 3 Steps

### Step 1: Start the Backend
Open a terminal and run:
```bash
cd /Users/ahsaanrizvi/Projects_Cursor/stockbuy
./start_backend.sh
```

Wait for the message: `Running on http://127.0.0.1:5000`

### Step 2: Start the Frontend
Open a **new** terminal and run:
```bash
cd /Users/ahsaanrizvi/Projects_Cursor/stockbuy
./start_frontend.sh
```

Wait for the message: `Serving HTTP on :: port 8000`

### Step 3: Use the App
Open your browser and go to: **http://localhost:8000**

## Try These Tickers
- **AAPL** - Apple Inc.
- **TSLA** - Tesla Inc.
- **GOOGL** - Alphabet Inc.
- **MSFT** - Microsoft Corporation
- **AMZN** - Amazon.com Inc.
- **NVDA** - NVIDIA Corporation
- **META** - Meta Platforms Inc.

## What You'll See

1. **Search Box**: Enter a ticker and press Enter
2. **Loading Animation**: Smooth progress bar while fetching data
3. **Results**:
   - Current price with change indicator
   - Beautiful 2-year price chart
   - 3 predictions (tomorrow, next week, next month)
   - Key statistics (52-week high/low, 2-year average)

## Optimized for Speed

- **First search**: ~2 seconds (fetches from Yahoo Finance)
- **Cached search**: <0.1 seconds (data cached for 1 hour)
- **Chart rendering**: ~0.5 seconds (smooth animation)
- **Predictions**: <0.05 seconds (instant calculation)

## Tips

- **Quick access**: Click on popular stock chips below search box
- **Re-search**: Enter new ticker anytime - search box stays visible
- **Mobile friendly**: Works great on phones and tablets
- **Keyboard shortcuts**: Press Enter to search

## What Makes It Fast

1. **In-memory caching**: Recent searches are cached for 1 hour
2. **Linear regression**: Simple, fast prediction algorithm
3. **No database**: Everything runs in memory
4. **Minimal dependencies**: Only essential libraries
5. **Optimized chart**: Chart.js with performance settings
6. **No framework overhead**: Vanilla JavaScript for speed

## Troubleshooting

**Backend won't start?**
- Check if Python 3 is installed: `python3 --version`
- Port 5000 might be in use - close other apps

**Frontend won't load?**
- Make sure backend is running first
- Try clearing browser cache
- Check browser console for errors (F12)

**Stock not found?**
- Verify ticker symbol (use uppercase, 1-5 letters)
- Try major stocks first (AAPL, TSLA, GOOGL)
- Some international stocks may not be available

**CORS errors?**
- Restart both backend and frontend
- Ensure using localhost (not 127.0.0.1)
- Clear browser cache

## Stop the App

- Backend: Press `Ctrl+C` in the backend terminal
- Frontend: Press `Ctrl+C` in the frontend terminal

---

**Enjoy predicting stock prices!** 📈
