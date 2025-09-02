import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Set matplotlib backend
plt.switch_backend('Agg')

# Page config
st.set_page_config(page_title="StockSight", layout="wide")

# Title
st.title("StockSight Dashboard")
st.write("Welcome to your stock forecasting dashboard!")

# Sidebar for file upload
st.sidebar.header("📁 Data Source")
data_source = st.sidebar.radio(
    "Choose your data:",
    ["📊 Use Default Apple Data", "📤 Upload Custom CSV"]
)

# Initialize df
df = None

if data_source == "📊 Use Default Apple Data":
    # Try to load the existing Apple stock data
    try:
        df = pd.read_csv("AAPL_stock_data_cleaned.csv")
        st.success("✅ Apple stock data loaded successfully!")
        st.sidebar.success("📊 Using default Apple (AAPL) stock data")
        
    except FileNotFoundError:
        st.error("❌ AAPL_stock_data_cleaned.csv not found!")
        st.info("Please ensure the CSV file is in the same directory as this app.")
        
        # Show what files are available
        st.write("📁 Files in current directory:")
        import os
        files = [f for f in os.listdir('.') if f.endswith('.csv')]
        if files:
            st.write("Available CSV files:", files)
        else:
            st.write("No CSV files found.")
            
    except Exception as e:
        st.error(f"❌ Error loading data: {e}")
        st.info("Please check your CSV file format.")

else:
    # File upload option
    st.sidebar.header("📤 Upload Custom CSV")
    uploaded_file = st.sidebar.file_uploader(
        "Choose a CSV file", 
        type=['csv'],
        help="Upload a CSV file with columns: Date, Close, High, Low, Open, Volume"
    )
    
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            st.success("✅ Custom CSV uploaded successfully!")
            st.sidebar.success(f"📤 Using uploaded file: {uploaded_file.name}")
            
        except Exception as e:
            st.error(f"❌ Error loading uploaded file: {e}")
            st.info("Please make sure you're uploading a valid CSV file.")
    
    else:
        st.info("📤 Please upload a CSV file to get started.")
        st.sidebar.info("💡 Tip: Your CSV should have columns like Date, Close, High, Low, Open, Volume")

# Process data if available
if df is not None:
    # Show basic info
    st.write(f"📊 Data loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    st.write("📋 Columns:", list(df.columns))
    
    # Show first few rows
    with st.expander("📈 View Data Preview", expanded=False):
        st.dataframe(df.head())
    
    # Process the data for analysis
    if 'Date' in df.columns and 'Close' in df.columns:
        # Convert Date column
        df['Date'] = pd.to_datetime(df['Date'])
        df.set_index('Date', inplace=True)
        
        # Ensure Close is numeric
        df['Close'] = pd.to_numeric(df['Close'], errors='coerce')
        df = df.dropna(subset=['Close'])
        
        if len(df) > 0:
            st.write("🎯 Data processed successfully!")
            
            # Calculate basic statistics
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("📉 Min Price", f"${df['Close'].min():.2f}")
            col2.metric("📈 Max Price", f"${df['Close'].max():.2f}")
            col3.metric("📊 Mean Price", f"${df['Close'].mean():.2f}")
            col4.metric("📅 Data Points", f"{len(df)}")
            
            # Create price chart
            st.write("📊 Stock Price Chart:")
            fig, ax = plt.subplots(figsize=(12, 6))
            ax.plot(df.index, df['Close'], color='#4F8BF9', linewidth=2)
            ax.set_title('Stock Price Chart', fontsize=16, fontweight='bold')
            ax.set_xlabel('Date')
            ax.set_ylabel('Price ($)')
            ax.grid(True, alpha=0.3)
            plt.xticks(rotation=45)
            st.pyplot(fig)
            
            # Show data summary
            with st.expander("📋 View Data Summary", expanded=False):
                st.dataframe(df.describe())
            
            # Additional analysis if we have more columns
            if 'Volume' in df.columns:
                st.write("📊 Volume Analysis:")
                col1, col2 = st.columns(2)
                
                with col1:
                    fig, ax = plt.subplots(figsize=(8, 4))
                    ax.plot(df.index, df['Volume'], color='#F97B4F', alpha=0.7)
                    ax.set_title('Trading Volume')
                    ax.set_xlabel('Date')
                    ax.set_ylabel('Volume')
                    ax.grid(True, alpha=0.3)
                    plt.xticks(rotation=45)
                    st.pyplot(fig)
                
                with col2:
                    fig, ax = plt.subplots(figsize=(8, 4))
                    ax.scatter(df['Close'], df['Volume'], alpha=0.6, color='#A14FF9')
                    ax.set_title('Price vs Volume')
                    ax.set_xlabel('Close Price ($)')
                    ax.set_ylabel('Volume')
                    ax.grid(True, alpha=0.3)
                    st.pyplot(fig)
            
        else:
            st.error("❌ No valid data found after processing.")
            
    else:
        st.error("❌ Required columns (Date, Close) not found in your CSV.")
        st.write("Your CSV should have columns like: Date, Close, High, Low, Open, Volume")
        
        # Show column mapping help
        st.info("💡 **Column Mapping Help:**")
        st.write("""
        - **Date**: Column containing dates (will be converted to datetime)
        - **Close**: Column containing closing prices (must be numeric)
        - **High**: Column containing high prices (optional)
        - **Low**: Column containing low prices (optional)
        - **Open**: Column containing opening prices (optional)
        - **Volume**: Column containing trading volume (optional)
        """)

# Footer
st.markdown("---")
st.write("Made with Streamlit | StockSight Dashboard")


