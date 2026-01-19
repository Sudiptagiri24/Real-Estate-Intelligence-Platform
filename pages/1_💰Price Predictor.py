import streamlit as st
import pickle
import pandas as pd
import numpy as np

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Price Predictor",
    page_icon="💰",
    layout="wide"
)

# --------------------------------------------------
# Load Data & Model
# --------------------------------------------------
@st.cache_data
def load_data():
    with open('df.pkl', 'rb') as file:
        df = pickle.load(file)
    with open('pipeline.pkl', 'rb') as file:
        pipeline = pickle.load(file)
    return df, pipeline

df, pipeline = load_data()

# --------------------------------------------------
# Page Header
# --------------------------------------------------
st.title("💰 Property Price Predictor")
st.markdown(
    """
    Estimate the **fair market price** of a property by entering
    key details such as location, size, rooms, and amenities.
    """
)

st.divider()

# --------------------------------------------------
# Input Sections
# --------------------------------------------------
st.header("🏡 Property Details")

col1, col2, col3 = st.columns(3)

with col1:
    property_type = st.selectbox("Property Type", ["flat", "house"])
    sector = st.selectbox("Sector", sorted(df['sector'].unique().tolist()))
    furnishing_type = st.selectbox(
        "Furnishing Type", sorted(df['furnishing_type'].unique().tolist())
    )

with col2:
    bedrooms = float(
        st.selectbox("Bedrooms", sorted(df['bedRoom'].unique().tolist()))
    )
    bathrooms = float(
        st.selectbox("Bathrooms", sorted(df['bathroom'].unique().tolist()))
    )
    balcony = st.selectbox(
        "Balconies", sorted(df['balcony'].unique().tolist())
    )

with col3:
    propery_age = st.selectbox(
        "Property Age", sorted(df['agePossession'].unique().tolist())
    )
    luxury_category = st.selectbox(
        "Luxury Category", sorted(df['luxury_category'].unique().tolist())
    )
    floor_category = st.selectbox(
        "Floor Category", sorted(df['floor_category'].unique().tolist())
    )

st.divider()

st.header("📐 Area & Additional Rooms")

col4, col5 = st.columns(2)

with col4:
    built_up_area = st.number_input(
        "Built Up Area (sq.ft)", min_value=100, step=50
    )

with col5:
    servant_room = float(st.selectbox("Servant Room", [0.0, 1.0]))
    store_room = float(st.selectbox("Store Room", [0.0, 1.0]))

# --------------------------------------------------
# Prediction
# --------------------------------------------------
if st.button("🔍 Predict Price"):

    if built_up_area <= 0:
        st.error("Built up area must be greater than 0.")
        st.stop()

    # Prepare input dataframe
    input_data = pd.DataFrame(
        [[
            property_type,
            sector,
            bedrooms,
            bathrooms,
            balcony,
            propery_age,
            built_up_area,
            servant_room,
            store_room,
            furnishing_type,
            luxury_category,
            floor_category
        ]],
        columns=[
            'property_type',
            'sector',
            'bedRoom',
            'bathroom',
            'balcony',
            'agePossession',
            'built_up_area',
            'servant room',
            'store room',
            'furnishing_type',
            'luxury_category',
            'floor_category'
        ]
    )

    # Prediction
    base_price = np.expm1(pipeline.predict(input_data))[0]

    # Price range (±10%)
    low_price = base_price * 0.9
    high_price = base_price * 1.1

    # Display result
    st.success(
        f"💰 Estimated Property Price Range: ₹ {low_price:.2f} Cr – ₹ {high_price:.2f} Cr"
    )

    # Explanation
    with st.expander("ℹ️ How is this price calculated?"):
        st.write(
            """
            The estimated price is generated using a machine learning model
            trained on historical real estate data. The model considers
            location, property size, rooms, amenities, and market patterns
            to provide a realistic price range.
            """
        )

# --------------------------------------------------
# Footer
# --------------------------------------------------
# st.caption("Powered by Machine Learning & Real Estate Market Data")s
