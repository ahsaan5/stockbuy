// Configuration
const API_BASE_URL = 'http://localhost:5000/api';

// State
let currentChart = null;

// DOM Elements
const tickerInput = document.getElementById('tickerInput');
const searchBtn = document.getElementById('searchBtn');
const searchButton = document.getElementById('searchButton');
const loadingContainer = document.getElementById('loadingContainer');
const errorContainer = document.getElementById('errorContainer');
const resultsSection = document.getElementById('resultsSection');
const popularStocks = document.getElementById('popularStocks');
const tryAgainBtn = document.getElementById('tryAgainBtn');

// Event Listeners
searchButton.addEventListener('click', handleSearch);
searchBtn.addEventListener('click', handleSearch);
tryAgainBtn.addEventListener('click', resetToSearch);

tickerInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        handleSearch();
    }
});

// Popular stock chips
document.querySelectorAll('.stock-chip').forEach(chip => {
    chip.addEventListener('click', (e) => {
        const ticker = e.target.dataset.ticker;
        tickerInput.value = ticker;
        handleSearch();
    });
});

// Main search handler
async function handleSearch() {
    const ticker = tickerInput.value.trim().toUpperCase();

    if (!ticker) {
        showError('Please enter a stock ticker');
        return;
    }

    if (!validateTicker(ticker)) {
        showError(`"${ticker}" is not a valid stock ticker format. Please use 1-5 uppercase letters (e.g., AAPL, TSLA, GOOGL)`);
        return;
    }

    // Show loading state
    showLoading(ticker);

    try {
        const data = await fetchStockData(ticker);
        displayResults(data);
    } catch (error) {
        console.error('Error:', error);
        showError(error.message || 'An error occurred while fetching stock data. Please try again.');
    }
}

// Validate ticker format
function validateTicker(ticker) {
    return /^[A-Z]{1,5}$/.test(ticker);
}

// Fetch stock data from API
async function fetchStockData(ticker) {
    const response = await fetch(`${API_BASE_URL}/stock/${ticker}`);

    if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.message || 'Failed to fetch stock data');
    }

    return await response.json();
}

// Show loading state
function showLoading(ticker) {
    // Hide other sections
    popularStocks.style.display = 'none';
    errorContainer.style.display = 'none';
    resultsSection.style.display = 'none';

    // Show loading
    loadingContainer.style.display = 'block';
    document.getElementById('loadingSubtext').textContent = `Fetching stock data for ${ticker}`;

    // Animate progress bar
    const progressFill = document.getElementById('progressFill');
    progressFill.style.width = '0%';
    setTimeout(() => {
        progressFill.style.width = '30%';
    }, 100);
    setTimeout(() => {
        progressFill.style.width = '60%';
    }, 500);
}

// Show error state
function showError(message) {
    loadingContainer.style.display = 'none';
    resultsSection.style.display = 'none';
    popularStocks.style.display = 'block';

    errorContainer.style.display = 'block';
    document.getElementById('errorMessage').textContent = message;
}

// Reset to search state
function resetToSearch() {
    errorContainer.style.display = 'none';
    resultsSection.style.display = 'none';
    popularStocks.style.display = 'block';
    tickerInput.value = '';
    tickerInput.focus();
}

// Display results
function displayResults(data) {
    // Hide loading and error
    loadingContainer.style.display = 'none';
    errorContainer.style.display = 'none';
    popularStocks.style.display = 'none';

    // Show results
    resultsSection.style.display = 'block';

    // Update stock info
    document.getElementById('companyName').textContent = `${data.company_name} (${data.ticker})`;
    document.getElementById('currentPrice').textContent = `$${data.current_price.toFixed(2)}`;

    // Update price change
    const priceChange = document.getElementById('priceChange');
    const changeSymbol = data.price_change >= 0 ? '▲' : '▼';
    const changeClass = data.price_change >= 0 ? 'positive' : 'negative';
    priceChange.textContent = `${changeSymbol} ${data.price_change >= 0 ? '+' : ''}${data.price_change.toFixed(2)} (${data.price_change_percent >= 0 ? '+' : ''}${data.price_change_percent.toFixed(2)}%)`;
    priceChange.className = `price-change ${changeClass}`;

    // Update last updated
    const lastUpdated = new Date(data.last_updated);
    document.getElementById('lastUpdated').textContent = `Last Updated: ${formatDateTime(lastUpdated)}`;

    // Render chart
    renderChart(data.historical_data);

    // Update predictions
    updatePredictions(data.predictions, data.current_price);

    // Update statistics
    document.getElementById('week52High').textContent = `$${data.statistics.week_52_high.toFixed(2)}`;
    document.getElementById('week52Low').textContent = `$${data.statistics.week_52_low.toFixed(2)}`;
    document.getElementById('average2yr').textContent = `$${data.statistics.average_2yr.toFixed(2)}`;

    // Scroll to results
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// Update predictions
function updatePredictions(predictions, currentPrice) {
    // Tomorrow
    document.getElementById('tomorrowPrice').textContent = `$${predictions.tomorrow.price.toFixed(2)}`;
    updatePredictionChange('tomorrowChange', predictions.tomorrow.change_percent);

    // Next Week
    document.getElementById('nextWeekPrice').textContent = `$${predictions.next_week.price.toFixed(2)}`;
    updatePredictionChange('nextWeekChange', predictions.next_week.change_percent);

    // Next Month
    document.getElementById('nextMonthPrice').textContent = `$${predictions.next_month.price.toFixed(2)}`;
    updatePredictionChange('nextMonthChange', predictions.next_month.change_percent);
}

// Update prediction change display
function updatePredictionChange(elementId, changePercent) {
    const element = document.getElementById(elementId);
    const changeSymbol = changePercent >= 0 ? '▲' : '▼';
    const changeClass = changePercent >= 0 ? 'positive' : 'negative';
    element.textContent = `${changeSymbol} ${changePercent >= 0 ? '+' : ''}${changePercent.toFixed(2)}%`;
    element.className = `prediction-change ${changeClass}`;
}

// Render price chart
function renderChart(historicalData) {
    const ctx = document.getElementById('priceChart').getContext('2d');

    // Destroy previous chart if exists
    if (currentChart) {
        currentChart.destroy();
    }

    // Prepare data
    const labels = historicalData.map(d => d.date);
    const prices = historicalData.map(d => d.close);

    // Calculate gradient
    const gradient = ctx.createLinearGradient(0, 0, 0, 400);
    gradient.addColorStop(0, 'rgba(59, 130, 246, 0.3)');
    gradient.addColorStop(1, 'rgba(59, 130, 246, 0.01)');

    // Create chart
    currentChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: 'Closing Price',
                data: prices,
                borderColor: '#3B82F6',
                backgroundColor: gradient,
                borderWidth: 2,
                fill: true,
                tension: 0.4,
                pointRadius: 0,
                pointHoverRadius: 6,
                pointHoverBackgroundColor: '#3B82F6',
                pointHoverBorderColor: '#FFFFFF',
                pointHoverBorderWidth: 2,
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            interaction: {
                intersect: false,
                mode: 'index',
            },
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    backgroundColor: '#1F2937',
                    padding: 12,
                    titleFont: {
                        size: 14,
                        weight: '600'
                    },
                    bodyFont: {
                        size: 16,
                        weight: '700',
                        family: 'SF Mono, Monaco, Consolas, monospace'
                    },
                    displayColors: false,
                    callbacks: {
                        label: function(context) {
                            return `$${context.parsed.y.toFixed(2)}`;
                        }
                    }
                }
            },
            scales: {
                x: {
                    grid: {
                        display: false
                    },
                    ticks: {
                        maxTicksLimit: 8,
                        maxRotation: 0,
                        color: '#6B7280',
                        font: {
                            size: 11
                        }
                    }
                },
                y: {
                    grid: {
                        color: '#E5E7EB',
                        drawBorder: false
                    },
                    ticks: {
                        color: '#6B7280',
                        font: {
                            size: 12,
                            family: 'SF Mono, Monaco, Consolas, monospace'
                        },
                        callback: function(value) {
                            return '$' + value.toFixed(0);
                        }
                    }
                }
            },
            animation: {
                duration: 500,
                easing: 'easeOutQuart'
            }
        }
    });
}

// Format date and time
function formatDateTime(date) {
    const options = {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    };
    return date.toLocaleDateString('en-US', options);
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    tickerInput.focus();
});
