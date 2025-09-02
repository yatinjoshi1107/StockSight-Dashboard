# StockSight Dashboard

A modern, interactive stock price forecasting dashboard built with Streamlit. Compare ARIMA, SARIMA, and Exponential Smoothing models to predict stock prices.

## Features

- 📊 **Interactive Dashboard**: Beautiful, responsive interface with multiple tabs
- 🤖 **Multiple Models**: ARIMA, SARIMA, and Exponential Smoothing forecasting
- 📈 **Real-time Analysis**: Upload your own CSV or use included sample data
- 💾 **Download Results**: Export forecasts and comparisons as CSV files
- 🎨 **Modern UI**: Clean, professional design with custom CSS styling

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. **Clone or download the project files**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify installation**:
   ```bash
   python test_app.py
   ```

## Usage

### Running the App

1. **Start the Streamlit app**:
   ```bash
   streamlit run app.py
   ```

2. **Open your browser** and navigate to the URL shown in the terminal (usually `http://localhost:8501`)

### Using the Dashboard

1. **Overview Tab**: View key metrics, price trends, and moving averages
2. **Modeling Tab**: Select and run individual forecasting models
3. **Comparison Tab**: Compare all models side-by-side
4. **Insights Tab**: Get model performance insights and tips

### Data Format

The app expects CSV files with these columns:
- `Date`: Date in YYYY-MM-DD format
- `Close`: Closing stock price
- `High`: Highest price of the day
- `Low`: Lowest price of the day
- `Open`: Opening stock price
- `Volume`: Trading volume

## Sample Data

The app includes sample Apple (AAPL) stock data from 2018-2019. You can:
- Use the default data to explore the app
- Upload your own CSV file via the sidebar
- Ensure your CSV follows the expected format

## Models Explained

- **ARIMA (AutoRegressive Integrated Moving Average)**: Good for trend-based forecasting
- **SARIMA (Seasonal ARIMA)**: Handles seasonal patterns in data
- **Exponential Smoothing**: Simple but effective for short-term predictions

## Troubleshooting

### Common Issues

1. **Import Errors**: Make sure all dependencies are installed:
   ```bash
   pip install -r requirements.txt
   ```

2. **CSV Format Issues**: Ensure your CSV has the correct column headers and date format

3. **Memory Issues**: Large datasets may cause performance issues. Consider using smaller time ranges

### Testing

Run the test script to verify everything works:
```bash
python test_app.py
```

## File Structure

```
FINALPROJECTINTERNSHIP/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── AAPL_stock_data_cleaned.csv   # Sample stock data
├── test_app.py                    # Dependency test script
└── README.md                      # This file
```

## Dependencies

- **streamlit**: Web app framework
- **pandas**: Data manipulation
- **numpy**: Numerical computing
- **matplotlib**: Plotting and visualization
- **scikit-learn**: Machine learning utilities
- **statsmodels**: Time series analysis models

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the dashboard.

## License

This project is open source and available under the MIT License.

---

**Made with ❤️ using Streamlit | StockSight Dashboard 2024**

