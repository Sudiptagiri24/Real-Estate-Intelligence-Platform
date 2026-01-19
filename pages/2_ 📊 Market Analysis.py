import streamlit as st
import pandas as pd
import pickle
import plotly.express as px
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import seaborn as sns

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Market Analysis",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# Load Data
# --------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv('datasets/data_viz1.csv')
    feature_text = pickle.load(open('datasets/feature_text.pkl', 'rb'))
    return df, feature_text

new_df, feature_text = load_data()

# --------------------------------------------------
# Page Header
# --------------------------------------------------
st.title("📊 Real Estate Market Analysis")
st.markdown(
    """
    Explore pricing trends, demand patterns, and property insights
    using interactive visual analytics.
    """
)

st.divider()

# --------------------------------------------------
# Sector Price per Sqft Geo Map
# --------------------------------------------------
st.header("🗺️ Sector-wise Price per Sqft")

group_df = new_df.groupby('sector')[[
    'price', 'price_per_sqft', 'built_up_area', 'latitude', 'longitude'
]].mean()

fig = px.scatter_mapbox(
    group_df,
    lat="latitude",
    lon="longitude",
    color="price_per_sqft",
    size="built_up_area",
    color_continuous_scale=px.colors.cyclical.IceFire,
    zoom=10,
    mapbox_style="open-street-map",
    height=650,
    hover_name=group_df.index,
    hover_data={
        "price_per_sqft": True,
        "built_up_area": True,
        "latitude": False,
        "longitude": False
    }
)

st.plotly_chart(fig, use_container_width=True)
st.caption("Darker colors indicate higher price per square foot.")

st.divider()

# --------------------------------------------------
# Features WordCloud
# --------------------------------------------------
st.header("☁️ Most Common Property Features")

wordcloud = WordCloud(
    width=900,
    height=500,
    background_color='white',
    stopwords=set(['s']),
    min_font_size=10
).generate(feature_text)

fig_wc, ax = plt.subplots(figsize=(10, 5))
ax.imshow(wordcloud, interpolation='bilinear')
ax.axis("off")

st.pyplot(fig_wc)
st.caption("Larger words represent more frequently mentioned features.")

st.divider()

# --------------------------------------------------
# Area vs Price Scatter Plot
# --------------------------------------------------
st.header("📐 Area vs Price Relationship")

property_type = st.selectbox("Select Property Type", ["flat", "house"])

filtered_df = new_df[new_df['property_type'] == property_type]

fig_area_price = px.scatter(
    filtered_df,
    x="built_up_area",
    y="price",
    color="bedRoom",
    title="Built-up Area vs Price",
    labels={
        "built_up_area": "Built-up Area (sq.ft)",
        "price": "Price (Cr)"
    }
)

st.plotly_chart(fig_area_price, use_container_width=True)
st.caption("Price generally increases with area and number of bedrooms.")

st.divider()

# --------------------------------------------------
# BHK Distribution Pie Chart
# --------------------------------------------------
st.header("🥧 BHK Distribution")

sector_options = sorted(new_df['sector'].unique().tolist())
sector_options.insert(0, 'Overall')

selected_sector = st.selectbox("Select Sector", sector_options)

if selected_sector == 'Overall':
    bhk_df = new_df
else:
    bhk_df = new_df[new_df['sector'] == selected_sector]

fig_bhk = px.pie(
    bhk_df,
    names='bedRoom',
    title="BHK Distribution"
)

st.plotly_chart(fig_bhk, use_container_width=True)
st.caption("Shows demand distribution across different BHK configurations.")

st.divider()

# --------------------------------------------------
# BHK Price Comparison (Box Plot)
# --------------------------------------------------
st.header("📦 BHK Price Comparison")

fig_box = px.box(
    new_df[new_df['bedRoom'] <= 4],
    x='bedRoom',
    y='price',
    title='Price Range by BHK',
    labels={
        'bedRoom': 'Bedrooms',
        'price': 'Price (Cr)'
    }
)

st.plotly_chart(fig_box, use_container_width=True)
st.caption("Highlights price spread and outliers across BHK types.")

st.divider()

# --------------------------------------------------
# Property Type Price Distribution
# --------------------------------------------------
st.header("📉 Price Distribution by Property Type")

fig_dist = plt.figure(figsize=(10, 4))
sns.histplot(
    new_df[new_df['property_type'] == 'house']['price'],
    kde=True,
    label='House'
)
sns.histplot(
    new_df[new_df['property_type'] == 'flat']['price'],
    kde=True,
    label='Flat'
)
plt.xlabel("Price (Cr)")
plt.ylabel("Count")
plt.legend()

st.pyplot(fig_dist)
st.caption("Compares price distribution between flats and independent houses.")

# --------------------------------------------------
# Footer
# --------------------------------------------------
# st.caption("Interactive Market Insights • Real Estate Analytics")
