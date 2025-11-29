# StockBuy - UI Design

## Design Philosophy
- Clean and minimal
- Focus on the data
- Professional but approachable
- Mobile-friendly layout
- Clear visual hierarchy

---

## Homepage / Search State

```
┌─────────────────────────────────────────────────────────────────────┐
│                                                                     │
│                          📈 StockBuy                                │
│                   Predict Stock Prices with AI                      │
│                                                                     │
│     ┌───────────────────────────────────────────────────────┐      │
│     │  Enter stock ticker (e.g., AAPL, TSLA, MSFT)      🔍 │      │
│     └───────────────────────────────────────────────────────┘      │
│                                                                     │
│                         [  Search  ]                                │
│                                                                     │
│                                                                     │
│                     Popular stocks to try:                          │
│                  [AAPL]  [TSLA]  [GOOGL]  [MSFT]                   │
│                                                                     │
│                                                                     │
│                                                                     │
│                                                                     │
│                                                                     │
│                                                                     │
│  ─────────────────────────────────────────────────────────────────  │
│  ⚠️  For educational purposes only. Not financial advice.          │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Results Page - Full Layout

```
┌─────────────────────────────────────────────────────────────────────┐
│  📈 StockBuy                                                        │
│  ─────────────────────────────────────────────────────────────────  │
│                                                                     │
│  ┌───────────────────────────────────────────────────────────┐     │
│  │  AAPL                                                  🔍 │     │
│  └───────────────────────────────────────────────────────────┘     │
│                                                                     │
│  ╔═══════════════════════════════════════════════════════════════╗ │
│  ║  Apple Inc. (AAPL)                                            ║ │
│  ║  ─────────────────────────────────────────────────────────── ║ │
│  ║  Current Price: $178.45                        ▲ +2.34 (1.3%)║ │
│  ║  Last Updated: Nov 22, 2025 10:30 AM                         ║ │
│  ╚═══════════════════════════════════════════════════════════════╝ │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │                                                             │   │
│  │  📊 2-Year Price History                                   │   │
│  │  ───────────────────────────────────────────────────────   │   │
│  │                                                             │   │
│  │  200 ┤                                        ╱──╲         │   │
│  │      │                                    ╱───    ╲        │   │
│  │  180 ┤                              ╱────╯         ─╲      │   │
│  │      │                        ╱─────                 ╲     │   │
│  │  160 ┤                  ╱─────                        ╲──  │   │
│  │      │            ╱─────                                   │   │
│  │  140 ┤      ╱─────                                         │   │
│  │      │╱─────                                               │   │
│  │  120 ┴──────┬──────┬──────┬──────┬──────┬──────┬──────┬── │   │
│  │      2023  Q2     Q4   2024  Q2     Q4   2025  Q2    Now │   │
│  │                                                             │   │
│  │  [Hover for details]                                       │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
│  ┌───────────────────────────────────────────────────────────────┐ │
│  │  🔮 Price Predictions                                         │ │
│  │  ─────────────────────────────────────────────────────────── │ │
│  │                                                               │ │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌──────────────┐ │ │
│  │  │   Tomorrow      │  │   Next Week     │  │  Next Month  │ │ │
│  │  │  ─────────────  │  │  ─────────────  │  │  ──────────  │ │ │
│  │  │                 │  │                 │  │              │ │ │
│  │  │    $179.20      │  │    $182.50      │  │   $188.90    │ │ │
│  │  │                 │  │                 │  │              │ │ │
│  │  │   ▲ +0.42%      │  │   ▲ +2.27%      │  │  ▲ +5.85%    │ │ │
│  │  │                 │  │                 │  │              │ │ │
│  │  └─────────────────┘  └─────────────────┘  └──────────────┘ │ │
│  │                                                               │ │
│  └───────────────────────────────────────────────────────────────┘ │
│                                                                     │
│  ┌───────────────────────────────────────────────────────────────┐ │
│  │  📊 Key Statistics                                            │ │
│  │  ─────────────────────────────────────────────────────────── │ │
│  │                                                               │ │
│  │  52-Week High        52-Week Low        2-Year Average       │ │
│  │     $198.23             $164.08             $172.50          │ │
│  │                                                               │ │
│  └───────────────────────────────────────────────────────────────┘ │
│                                                                     │
│                                                                     │
│  ─────────────────────────────────────────────────────────────────  │
│  ⚠️  For educational purposes only. Not financial advice.          │
│  Predictions based on 2-year historical trends using linear        │
│  regression. Past performance does not guarantee future results.   │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Loading State

```
┌─────────────────────────────────────────────────────────────────────┐
│  📈 StockBuy                                                        │
│  ─────────────────────────────────────────────────────────────────  │
│                                                                     │
│  ┌───────────────────────────────────────────────────────────┐     │
│  │  AAPL                                                  🔍 │     │
│  └───────────────────────────────────────────────────────────┘     │
│                                                                     │
│                                                                     │
│                                                                     │
│                          ⏳ Loading...                              │
│                                                                     │
│                   Fetching stock data for AAPL                      │
│                                                                     │
│                     ┌────────────────────┐                          │
│                     │████████░░░░░░░░░░░░│ 60%                     │
│                     └────────────────────┘                          │
│                                                                     │
│                                                                     │
│                                                                     │
│                                                                     │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Error State

```
┌─────────────────────────────────────────────────────────────────────┐
│  📈 StockBuy                                                        │
│  ─────────────────────────────────────────────────────────────────  │
│                                                                     │
│  ┌───────────────────────────────────────────────────────────┐     │
│  │  XYZ123                                                🔍 │     │
│  └───────────────────────────────────────────────────────────┘     │
│                                                                     │
│                                                                     │
│                  ╔══════════════════════════════╗                   │
│                  ║                              ║                   │
│                  ║      ⚠️  Stock Not Found     ║                   │
│                  ║                              ║                   │
│                  ║   "XYZ123" is not a valid    ║                   │
│                  ║   stock ticker.              ║                   │
│                  ║                              ║                   │
│                  ║   Please try:                ║                   │
│                  ║   • AAPL (Apple)             ║                   │
│                  ║   • TSLA (Tesla)             ║                   │
│                  ║   • GOOGL (Google)           ║                   │
│                  ║                              ║                   │
│                  ║      [  Try Again  ]         ║                   │
│                  ║                              ║                   │
│                  ╚══════════════════════════════╝                   │
│                                                                     │
│                                                                     │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Mobile View (Portrait)

```
┌──────────────────────────┐
│  📈 StockBuy             │
│  ──────────────────────  │
│                          │
│  ┌────────────────────┐  │
│  │  AAPL           🔍 │  │
│  └────────────────────┘  │
│                          │
│  ╔════════════════════╗  │
│  ║ Apple Inc. (AAPL) ║  │
│  ║ ──────────────     ║  │
│  ║ $178.45           ║  │
│  ║ ▲ +2.34 (1.3%)    ║  │
│  ╚════════════════════╝  │
│                          │
│  ┌────────────────────┐  │
│  │ 📊 2-Year History  │  │
│  │                    │  │
│  │  200┤      ╱──╲    │  │
│  │  180┤  ╱───    ╲   │  │
│  │  160┤╱─         ╲─ │  │
│  │  140┴────────────  │  │
│  │   2023      2025  │  │
│  └────────────────────┘  │
│                          │
│  🔮 Predictions          │
│  ──────────────────────  │
│                          │
│  ┌────────────────────┐  │
│  │   Tomorrow         │  │
│  │   $179.20          │  │
│  │   ▲ +0.42%         │  │
│  └────────────────────┘  │
│                          │
│  ┌────────────────────┐  │
│  │   Next Week        │  │
│  │   $182.50          │  │
│  │   ▲ +2.27%         │  │
│  └────────────────────┘  │
│                          │
│  ┌────────────────────┐  │
│  │   Next Month       │  │
│  │   $188.90          │  │
│  │   ▲ +5.85%         │  │
│  └────────────────────┘  │
│                          │
│  📊 Statistics          │
│  ──────────────────────  │
│  52W High:   $198.23    │
│  52W Low:    $164.08    │
│  2Y Average: $172.50    │
│                          │
│  ──────────────────────  │
│  ⚠️  Not financial      │
│  advice. Educational    │
│  purposes only.         │
└──────────────────────────┘
```

---

## Component Breakdown

### 1. Header
```
┌──────────────────────────────────────┐
│  📈 StockBuy                         │
│  Predict Stock Prices with AI        │
└──────────────────────────────────────┘
```
- App logo/icon (chart emoji)
- App name: Large, bold
- Tagline: Smaller, light text

### 2. Search Input
```
┌────────────────────────────────────┐
│  Enter stock ticker...         🔍 │
└────────────────────────────────────┘
```
- Full-width input field
- Placeholder text with examples
- Search icon on right
- Focus state with border highlight

### 3. Stock Info Card
```
╔═════════════════════════════════════╗
║  Apple Inc. (AAPL)                  ║
║  ───────────────────────────────    ║
║  Current Price: $178.45             ║
║  ▲ +2.34 (1.3%)                     ║
║  Last Updated: Nov 22, 2025 10:30   ║
╚═════════════════════════════════════╝
```
- Company name and ticker
- Current price (large)
- Change indicator with color
- Timestamp

### 4. Chart Container
```
┌─────────────────────────────────────┐
│  📊 2-Year Price History            │
│  ───────────────────────────────    │
│                                     │
│  [Interactive line chart here]      │
│                                     │
│  Hover for details                  │
└─────────────────────────────────────┘
```
- Section title
- Chart area with axes
- Interactive tooltips
- Time range labels

### 5. Prediction Cards (3-column grid)
```
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│  Tomorrow    │  │  Next Week   │  │  Next Month  │
│  ──────────  │  │  ──────────  │  │  ──────────  │
│  $179.20     │  │  $182.50     │  │  $188.90     │
│  ▲ +0.42%    │  │  ▲ +2.27%    │  │  ▲ +5.85%    │
└──────────────┘  └──────────────┘  └──────────────┘
```
- Equal width cards
- Time period label
- Predicted price (large)
- Percentage change with arrow
- Green for positive, red for negative

### 6. Statistics Row
```
┌─────────────────────────────────────────────┐
│  52-Week High    52-Week Low    2Y Average │
│     $198.23         $164.08       $172.50  │
└─────────────────────────────────────────────┘
```
- 3-column layout
- Label above value
- Aligned values

### 7. Footer Disclaimer
```
────────────────────────────────────────────
⚠️  For educational purposes only.
Not financial advice. Predictions based on
2-year historical trends.
```
- Warning icon
- Clear, readable text
- Always visible
- Muted color but readable

---

## Color Scheme

### Primary Colors
```
Background:     #FFFFFF (White)
Text:           #1F2937 (Dark Gray)
Accent:         #3B82F6 (Blue)
Border:         #E5E7EB (Light Gray)
```

### Semantic Colors
```
Positive/Up:    #10B981 (Green)
Negative/Down:  #EF4444 (Red)
Warning:        #F59E0B (Amber)
Neutral:        #6B7280 (Gray)
```

### Component Colors
```
Card Background:    #F9FAFB (Off-white)
Card Border:        #E5E7EB (Light Gray)
Input Border:       #D1D5DB (Medium Gray)
Input Focus:        #3B82F6 (Blue)
Button:             #3B82F6 (Blue)
Button Hover:       #2563EB (Darker Blue)
```

---

## Typography

### Font Families
```
Primary:    -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif
Monospace:  "SF Mono", Monaco, Consolas, monospace (for prices)
```

### Font Sizes
```
Hero Title:       48px / 3rem
Page Title:       32px / 2rem
Section Header:   24px / 1.5rem
Body Text:        16px / 1rem
Small Text:       14px / 0.875rem
Disclaimer:       12px / 0.75rem

Price Display:    36px / 2.25rem (bold, monospace)
Prediction:       28px / 1.75rem (bold, monospace)
Statistics:       20px / 1.25rem (monospace)
```

---

## Spacing & Layout

### Container
```
Max Width:  1200px
Padding:    24px (desktop), 16px (mobile)
Margin:     Auto-centered
```

### Component Spacing
```
Section Gap:        32px
Card Padding:       24px
Input Padding:      12px 16px
Button Padding:     10px 24px
Grid Gap:           16px
```

### Responsive Breakpoints
```
Mobile:     < 640px
Tablet:     640px - 1024px
Desktop:    > 1024px
```

---

## Interactive States

### Input Field
```
Default:    Border #D1D5DB
Hover:      Border #9CA3AF
Focus:      Border #3B82F6, Shadow
Error:      Border #EF4444
```

### Buttons
```
Default:    Background #3B82F6
Hover:      Background #2563EB, lift shadow
Active:     Background #1D4ED8, pressed
Disabled:   Background #9CA3AF, no pointer
```

### Cards
```
Default:    Background #F9FAFB, Border #E5E7EB
Hover:      Border #3B82F6, subtle lift
```

---

## Accessibility Notes

1. **Color Contrast**: All text meets WCAG AA standards (4.5:1 minimum)
2. **Focus Indicators**: Clear blue outline on all interactive elements
3. **Screen Readers**: Proper ARIA labels and semantic HTML
4. **Keyboard Navigation**: Full tab order support
5. **Text Sizing**: Respects user browser font size settings
6. **Color Independence**: Don't rely solely on color (use arrows + colors)

---

## Animation Guidelines

### Timing
```
Fast:       150ms (hover states)
Normal:     300ms (page transitions)
Slow:       500ms (chart rendering)
```

### Easing
```
Default:    ease-in-out
Enter:      ease-out
Exit:       ease-in
```

### What to Animate
- ✅ Chart drawing (smooth line animation)
- ✅ Card entrance (fade + slide up)
- ✅ Loading spinner
- ✅ Hover states (subtle lift)
- ❌ Don't animate text (readability)
- ❌ Don't animate on scroll (keep it simple)

---

This design prioritizes clarity and usability while maintaining a professional appearance suitable for financial data.
