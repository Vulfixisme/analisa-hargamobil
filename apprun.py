import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set page config
st.set_page_config(
    page_title="AutoScout24 Dashboard",
    page_icon=":car:",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 1rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        color: white;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
    }
    .insight-box {
        background-color: #e8f4f8;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #00b4d8;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Load data function
@st.cache_data
def load_data():
    file_path = 'autos.csv'
    df = pd.read_csv(file_path, encoding='latin-1')
    return df

# Data cleaning function
def clean_data(df):
    df_clean = df.copy()
    
    # Fill missing values
    df_clean['vehicleType'].fillna('Unknown', inplace=True)
    df_clean['gearbox'].fillna('Unknown', inplace=True)
    df_clean['model'].fillna('Unknown', inplace=True)
    df_clean['fuelType'].fillna('Unknown', inplace=True)
    df_clean['notRepairedDamage'].fillna('Unknown', inplace=True)
    
    # Remove duplicates
    df_clean = df_clean.drop_duplicates()
    
    # Convert date columns
    df_clean['dateCrawled'] = pd.to_datetime(df_clean['dateCrawled'])
    df_clean['dateCreated'] = pd.to_datetime(df_clean['dateCreated'])
    df_clean['lastSeen'] = pd.to_datetime(df_clean['lastSeen'])
    
    # Extract date features
    df_clean['crawl_year'] = df_clean['dateCrawled'].dt.year
    df_clean['crawl_month'] = df_clean['dateCrawled'].dt.month
    df_clean['created_year'] = df_clean['dateCreated'].dt.year
    df_clean['created_month'] = df_clean['dateCreated'].dt.month
    
    # Remove price outliers
    df_clean = df_clean[(df_clean['price'] > 100) & (df_clean['price'] <= 500000)]
    
    # Remove kilometer outliers
    df_clean = df_clean[df_clean['kilometer'] <= 1000000]
    
    # Filter valid registration years
    df_clean = df_clean[(df_clean['yearOfRegistration'] >= 1950) & (df_clean['yearOfRegistration'] <= 2016)]
    
    return df_clean

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>AutoScout24 Vehicle Analysis Dashboard</h1>
        <p>Comprehensive Analysis of Used Car Market in Germany</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Load data
    try:
        df = load_data()
        df_clean = clean_data(df)
        
        # Sidebar
        with st.sidebar:
            st.image("https://img.icons8.com/color/96/000000/car--v1.png", width=80)
            st.title("Dashboard Filters")
            st.markdown("---")
            
            # Brand filter
            brands = ['All'] + sorted(df_clean['brand'].unique())
            selected_brand = st.selectbox("Select Brand", brands)
            
            # Price range filter
            min_price = int(df_clean['price'].min())
            max_price = int(df_clean['price'].max())
            price_range = st.slider(
                "Price Range (EUR)",
                min_price, max_price,
                (min_price, 50000)
            )
            
            # Year range filter
            min_year = int(df_clean['yearOfRegistration'].min())
            max_year = int(df_clean['yearOfRegistration'].max())
            year_range = st.slider(
                "Registration Year",
                min_year, max_year,
                (2000, 2016)
            )
            
            # Vehicle type filter
            vehicle_types = ['All'] + sorted(df_clean['vehicleType'].unique())
            selected_type = st.selectbox("Vehicle Type", vehicle_types)
            
            st.markdown("---")
            st.caption("Data Source: AutoScout24 Dataset")
            st.caption(f"Total Listings: {len(df_clean):,}")
        
        # Apply filters
        filtered_df = df_clean.copy()
        if selected_brand != 'All':
            filtered_df = filtered_df[filtered_df['brand'] == selected_brand]
        filtered_df = filtered_df[
            (filtered_df['price'] >= price_range[0]) &
            (filtered_df['price'] <= price_range[1]) &
            (filtered_df['yearOfRegistration'] >= year_range[0]) &
            (filtered_df['yearOfRegistration'] <= year_range[1])
        ]
        if selected_type != 'All':
            filtered_df = filtered_df[filtered_df['vehicleType'] == selected_type]
        
        # Key Metrics Row
        st.subheader("Key Market Metrics")
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.markdown("""
            <div class="metric-card">
                <h3>Avg Price</h3>
                <h2>EUR {:,}</h2>
            </div>
            """.format(int(filtered_df['price'].mean())), unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="metric-card">
                <h3>Median Price</h3>
                <h2>EUR {:,}</h2>
            </div>
            """.format(int(filtered_df['price'].median())), unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div class="metric-card">
                <h3>Avg Power</h3>
                <h2>{:.0f} PS</h2>
            </div>
            """.format(filtered_df['powerPS'].mean()), unsafe_allow_html=True)
        
        with col4:
            st.markdown("""
            <div class="metric-card">
                <h3>Avg KM</h3>
                <h2>{:,.0f} km</h2>
            </div>
            """.format(filtered_df['kilometer'].mean()), unsafe_allow_html=True)
        
        with col5:
            st.markdown("""
            <div class="metric-card">
                <h3>Total Listings</h3>
                <h2>{:,}</h2>
            </div>
            """.format(len(filtered_df)), unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Row 1: Price Distribution and Price by Year
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Price Distribution")
            fig1, ax1 = plt.subplots(figsize=(10, 6))
            ax1.hist(filtered_df['price'], bins=50, color='steelblue', edgecolor='black', alpha=0.7)
            ax1.axvline(filtered_df['price'].mean(), color='red', linestyle='--', 
                       label=f'Mean: EUR {filtered_df["price"].mean():.0f}')
            ax1.axvline(filtered_df['price'].median(), color='green', linestyle='--', 
                       label=f'Median: EUR {filtered_df["price"].median():.0f}')
            ax1.set_xlabel('Price (EUR)')
            ax1.set_ylabel('Frequency')
            ax1.set_title('Distribution of Vehicle Prices', fontweight='bold')
            ax1.legend()
            plt.tight_layout()
            st.pyplot(fig1)
        
        with col2:
            st.subheader("Average Price by Year")
            year_price = filtered_df.groupby('yearOfRegistration')['price'].mean().sort_index()
            # Fix: Convert index and values to list for compatibility
            years = year_price.index.tolist()
            prices = year_price.values.tolist()
            fig2, ax2 = plt.subplots(figsize=(10, 6))
            ax2.plot(years, prices, marker='o', linewidth=2, 
                    markersize=4, color='darkgreen')
            ax2.set_xlabel('Registration Year')
            ax2.set_ylabel('Average Price (EUR)')
            ax2.set_title('Average Price Trend by Registration Year', fontweight='bold')
            ax2.grid(True, alpha=0.3)
            plt.tight_layout()
            st.pyplot(fig2)
        
        # Row 2: Top Brands and Vehicle Type Distribution
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Top 10 Brands by Average Price")
            top_brands = filtered_df.groupby('brand')['price'].agg(['mean', 'count']).sort_values('mean', ascending=False).head(10)
            fig3, ax3 = plt.subplots(figsize=(10, 6))
            bars = ax3.barh(range(len(top_brands)), top_brands['mean'].values, color='steelblue', edgecolor='black')
            ax3.set_yticks(range(len(top_brands)))
            ax3.set_yticklabels(top_brands.index.tolist())
            ax3.set_xlabel('Average Price (EUR)')
            ax3.set_title('Top 10 Brands by Average Price', fontweight='bold')
            for i, (idx, row) in enumerate(top_brands.iterrows()):
                ax3.text(row['mean'] + 500, i, f'EUR {row["mean"]:.0f}', va='center')
            plt.tight_layout()
            st.pyplot(fig3)
        
        with col2:
            st.subheader("Vehicle Type Distribution")
            vtype_count = filtered_df['vehicleType'].value_counts().head(8)
            fig4, ax4 = plt.subplots(figsize=(10, 6))
            colors = plt.cm.Set3(range(len(vtype_count)))
            ax4.bar(range(len(vtype_count)), vtype_count.values, color=colors, edgecolor='black')
            ax4.set_xticks(range(len(vtype_count)))
            ax4.set_xticklabels(vtype_count.index.tolist(), rotation=45, ha='right')
            ax4.set_ylabel('Number of Listings')
            ax4.set_title('Distribution of Vehicle Types', fontweight='bold')
            for i, (vtype, count) in enumerate(vtype_count.items()):
                ax4.text(i, count + 1000, f'{count:,}', ha='center', fontsize=9)
            plt.tight_layout()
            st.pyplot(fig4)
        
        # Row 3: Fuel Type and Gearbox Analysis
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Average Price by Fuel Type")
            fuel_price = filtered_df.groupby('fuelType')['price'].agg(['mean', 'count']).sort_values('mean', ascending=False)
            fuel_price = fuel_price[fuel_price['count'] > 100]
            fig5, ax5 = plt.subplots(figsize=(10, 6))
            bars = ax5.bar(range(len(fuel_price)), fuel_price['mean'].values, color='lightgreen', edgecolor='black')
            ax5.set_xticks(range(len(fuel_price)))
            ax5.set_xticklabels(fuel_price.index.tolist(), rotation=45, ha='right')
            ax5.set_ylabel('Average Price (EUR)')
            ax5.set_title('Average Price by Fuel Type', fontweight='bold')
            for i, (idx, row) in enumerate(fuel_price.iterrows()):
                ax5.text(i, row['mean'] + 500, f'EUR {row["mean"]:.0f}', ha='center')
            plt.tight_layout()
            st.pyplot(fig5)
        
        with col2:
            st.subheader("Average Price by Gearbox Type")
            gear_price = filtered_df.groupby('gearbox')['price'].agg(['mean', 'count']).sort_values('mean', ascending=False)
            gear_price = gear_price[gear_price['count'] > 100]
            fig6, ax6 = plt.subplots(figsize=(10, 6))
            bars = ax6.bar(range(len(gear_price)), gear_price['mean'].values, color='coral', edgecolor='black')
            ax6.set_xticks(range(len(gear_price)))
            ax6.set_xticklabels(gear_price.index.tolist(), rotation=45, ha='right')
            ax6.set_ylabel('Average Price (EUR)')
            ax6.set_title('Average Price by Gearbox Type', fontweight='bold')
            for i, (idx, row) in enumerate(gear_price.iterrows()):
                ax6.text(i, row['mean'] + 500, f'EUR {row["mean"]:.0f}', ha='center')
            plt.tight_layout()
            st.pyplot(fig6)
        
        # Row 4: Kilometer vs Price and Power vs Price
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Kilometer vs Price")
            sample = filtered_df.sample(n=min(5000, len(filtered_df)), random_state=42)
            fig7, ax7 = plt.subplots(figsize=(10, 6))
            ax7.scatter(sample['kilometer'].values, sample['price'].values, alpha=0.3, s=10, color='purple')
            ax7.set_xlabel('Kilometer')
            ax7.set_ylabel('Price (EUR)')
            ax7.set_title('Relationship: Kilometer vs Price', fontweight='bold')
            ax7.grid(True, alpha=0.3)
            plt.tight_layout()
            st.pyplot(fig7)
        
        with col2:
            st.subheader("Power (PS) vs Price")
            fig8, ax8 = plt.subplots(figsize=(10, 6))
            ax8.scatter(filtered_df['powerPS'].values, filtered_df['price'].values, alpha=0.2, s=5, color='darkgreen')
            # Add trend line
            z = np.polyfit(filtered_df['powerPS'].values, filtered_df['price'].values, 1)
            p = np.poly1d(z)
            power_sorted = np.sort(filtered_df['powerPS'].values)
            ax8.plot(power_sorted, p(power_sorted), "r--", linewidth=2, label='Trend Line')
            ax8.set_xlabel('Power (PS)')
            ax8.set_ylabel('Price (EUR)')
            ax8.set_title('Relationship: Power vs Price', fontweight='bold')
            ax8.legend()
            ax8.grid(True, alpha=0.3)
            plt.tight_layout()
            st.pyplot(fig8)
        
        # Correlation Matrix
        st.subheader("Correlation Matrix")
        numeric_cols = ['price', 'powerPS', 'kilometer', 'yearOfRegistration', 'nrOfPictures']
        correlation = filtered_df[numeric_cols].corr()
        fig9, ax9 = plt.subplots(figsize=(10, 8))
        sns.heatmap(correlation, annot=True, cmap='coolwarm', center=0, square=True,
                   linewidths=1, cbar_kws={"shrink": 0.8}, ax=ax9)
        ax9.set_title('Correlation Matrix of Numeric Variables', fontweight='bold')
        plt.tight_layout()
        st.pyplot(fig9)
        
        # Key Insights
        st.markdown("---")
        st.subheader("Key Insights")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            <div class="insight-box">
                <h4>Price & Value</h4>
                <ul>
                    <li>Average price: <b>EUR {:,}</b></li>
                    <li>Median price: <b>EUR {:,}</b> (more representative)</li>
                    <li>Price range: <b>EUR {:,} - EUR {:,}</b></li>
                    <li>Standard deviation: <b>EUR {:,}</b> (high price variability)</li>
                </ul>
            </div>
            """.format(
                int(filtered_df['price'].mean()),
                int(filtered_df['price'].median()),
                int(filtered_df['price'].min()),
                int(filtered_df['price'].max()),
                int(filtered_df['price'].std())
            ), unsafe_allow_html=True)
            
            st.markdown("""
            <div class="insight-box">
                <h4>Top Brands by Price</h4>
                <ol>
                    <li><b>{}</b> - EUR {:.0f}</li>
                    <li><b>{}</b> - EUR {:.0f}</li>
                    <li><b>{}</b> - EUR {:.0f}</li>
                </ol>
            </div>
            """.format(
                top_brands.index[0], top_brands.iloc[0]['mean'],
                top_brands.index[1] if len(top_brands) > 1 else '-', 
                top_brands.iloc[1]['mean'] if len(top_brands) > 1 else 0,
                top_brands.index[2] if len(top_brands) > 2 else '-',
                top_brands.iloc[2]['mean'] if len(top_brands) > 2 else 0
            ), unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="insight-box">
                <h4>Key Correlations</h4>
                <ul>
                    <li>Price vs Year: <b>{:.3f}</b> (newer = more expensive)</li>
                    <li>Price vs Power: <b>{:.3f}</b> (more power = more expensive)</li>
                    <li>Price vs Kilometer: <b>{:.3f}</b> (more km = cheaper)</li>
                </ul>
            </div>
            """.format(
                correlation.loc['price', 'yearOfRegistration'] if 'yearOfRegistration' in correlation.columns else 0,
                correlation.loc['price', 'powerPS'] if 'powerPS' in correlation.columns else 0,
                correlation.loc['price', 'kilometer'] if 'kilometer' in correlation.columns else 0
            ), unsafe_allow_html=True)
            
            st.markdown("""
            <div class="insight-box">
                <h4>Most Common Vehicle Types</h4>
                <ol>
                    <li><b>Limousine</b> - {:,} listings</li>
                    <li><b>Kleinwagen</b> - {:,} listings</li>
                    <li><b>Kombi</b> - {:,} listings</li>
                </ol>
            </div>
            """.format(
                vtype_count.iloc[0] if len(vtype_count) > 0 else 0,
                vtype_count.iloc[1] if len(vtype_count) > 1 else 0,
                vtype_count.iloc[2] if len(vtype_count) > 2 else 0
            ), unsafe_allow_html=True)
        
        # Data Quality Summary
        st.markdown("---")
        st.subheader("Data Quality Summary")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Original Records", f"{len(df):,}")
        with col2:
            st.metric("After Cleaning", f"{len(df_clean):,}")
        with col3:
            st.metric("Unique Brands", f"{df_clean['brand'].nunique()}")
        with col4:
            st.metric("Unique Models", f"{df_clean['model'].nunique()}")
        
        # Footer
        st.markdown("---")
        st.markdown(
            "<p style='text-align: center; color: gray;'>Dashboard created with Streamlit | Data Source: AutoScout24 Germany | Analysis Date: 2026</p>",
            unsafe_allow_html=True
        )
        
    except FileNotFoundError:
        st.error("Dataset 'autos.csv' not found! Please make sure the file is in the correct directory.")
        st.info("Please upload the autos.csv file to the same directory as this script.")

if __name__ == "__main__":
    main()