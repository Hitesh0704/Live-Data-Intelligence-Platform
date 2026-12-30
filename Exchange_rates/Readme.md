# Exchange Rates Analysis & Monitoring

## Project Overview
This module is part of the Live Data Intelligence Platform. It collects daily foreign exchange reference rates using the Frankfurter API, processes the data with Python, stores historical records in MySQL, and visualizes currency comparisons and trends using Power BI.

## Tech Stack
- **Python:** API integration and data processing
- **Frankfurter API:** Exchange rate data
- **Pandas:** Data transformation
- **MySQL:** Data storage and duplicate prevention
- **Power BI:** Interactive dashboard
- **Git & GitHub:** Version control

## Workflow
1. Fetch exchange rates against USD using the Frankfurter API.
2. Process the API response into a structured Pandas DataFrame.
3. Store exchange rate records in CSV.
4. Insert records into MySQL.
5. Prevent duplicate entries using a unique database constraint.
6. Visualize currency comparisons and trends in Power BI.

## Project Files
| File | Description |
|---|---|
| `exchange_api.py` | Fetches and processes API data |
| `exchange_data.csv` | Exchange rate dataset |
| `exchange_rates.sql` | MySQL table creation script |
| `Exchange Rate Dashboard.pbix` | Power BI dashboard |

## Dashboard Features
- Total currencies tracked
- Highest exchange rate
- Average exchange rate
- Currency-wise comparison
- Historical exchange rate trends
- Currency and date filters

## Data Source
[Frankfurter API](https://frankfurter.dev/)

**Note:** Frankfurter provides daily reference exchange rates, not real-time market quotes.

## Future Improvements
- Add more base currencies.
- Automate periodic data collection.
- Expand historical trend analysis.
- Integrate additional economic indicators.
