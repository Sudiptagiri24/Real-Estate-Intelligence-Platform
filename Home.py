import streamlit as st

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Real Estate Intelligence Platform",
    page_icon="🏠",
    layout="wide"
)

# --------------------------------------------------
# Main Header
# --------------------------------------------------
st.title("🏠 Real Estate Intelligence Platform")

st.markdown(
    """
    Make **smarter property decisions** using  
    **price prediction**, **market analysis**,  
    and **apartment recommendations** — all in one place.
    """
)

st.divider()

# --------------------------------------------------
# App Modules Section
# --------------------------------------------------
st.header("🚀 App Modules")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("💰 Property Price Predictor")
    st.write(
        """
        Estimate the **fair market price range** of a property by entering
        key details such as location, size, configuration, and amenities.

        📌 Powered by **machine learning models** trained on real estate data.
        """
    )

with col2:
    st.subheader("📊 Real Estate Market Analysis")
    st.write(
        """
        Explore the real estate market using **interactive visual analytics**.

        📌 Includes sector-wise pricing maps,  
        area vs price trends, BHK distribution,  
        and feature-based insights.
        """
    )

with col3:
    st.subheader("🏢 Apartment Recommendation System")
    st.write(
        """
        Find nearby apartments and get **smart recommendations**
        based on similarity.

        📌 Search by location & radius,  
        select an apartment, and discover similar options
        with direct listing links.
        """
    )

st.divider()

# --------------------------------------------------
# How to Use
# --------------------------------------------------
st.header("🧭 How to Use This App")

st.markdown(
    """
    1️⃣ Use the **sidebar navigation** to select a module  
    2️⃣ Enter required inputs or filters  
    3️⃣ View predictions, analytics, or recommendations  
    4️⃣ Click apartment links to explore real listings
    """
)

st.success("👈 Select a module from the **sidebar** to get started")

# --------------------------------------------------
# Sidebar Hint
# --------------------------------------------------
st.sidebar.success("⬅️ Choose a module to begin")
