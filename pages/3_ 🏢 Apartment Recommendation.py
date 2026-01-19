import streamlit as st
import pickle
import pandas as pd

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Apartment Recommendation",
    page_icon="🏢",
    layout="wide"
)

# --------------------------------------------------
# Load Data
# --------------------------------------------------
@st.cache_data
def load_data():
    location_df = pickle.load(open('datasets/location_distance.pkl', 'rb'))
    cosine_sim1 = pickle.load(open('datasets/cosine_sim1.pkl', 'rb'))
    cosine_sim2 = pickle.load(open('datasets/cosine_sim2.pkl', 'rb'))
    cosine_sim3 = pickle.load(open('datasets/cosine_sim3.pkl', 'rb'))
    links_df = pd.read_pickle("datasets/links.pkl")
    return location_df, cosine_sim1, cosine_sim2, cosine_sim3, links_df

location_df, cosine_sim1, cosine_sim2, cosine_sim3, links_df = load_data()

# --------------------------------------------------
# Recommendation Function
# --------------------------------------------------
def recommend_properties(property_name, top_n=5):

    cosine_sim_matrix = (
        0.5 * cosine_sim1 +
        0.8 * cosine_sim2 +
        1.0 * cosine_sim3
    )

    idx = location_df.index.get_loc(property_name)
    sim_scores = list(enumerate(cosine_sim_matrix[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

    top_indices = [i[0] for i in sim_scores[1:top_n + 1]]
    top_scores = [i[1] for i in sim_scores[1:top_n + 1]]

    rec_df = pd.DataFrame({
        "PropertyName": location_df.index[top_indices],
        "SimilarityScore": top_scores
    })

    # --------------------------------------------------
    # Attach Links
    # --------------------------------------------------
    rec_df = rec_df.merge(
        links_df,
        on="PropertyName",
        how="left"
    )

    return rec_df

# --------------------------------------------------
# Page Header
# --------------------------------------------------
st.title("🏢 Apartment Recommendation System")
st.markdown(
    "Find nearby apartments and get **smart recommendations** based on similarity."
)

st.divider()

# --------------------------------------------------
# STEP 1: Location & Radius Search
# --------------------------------------------------
st.header("📍 Step 1: Search Nearby Apartments")

col1, col2 = st.columns(2)

with col1:
    selected_location = st.selectbox(
        "Select Location",
        sorted(location_df.columns)
    )

with col2:
    radius = st.number_input(
        "Radius (km)",
        min_value=1,
        step=1
    )

if "nearby_apartments" not in st.session_state:
    st.session_state.nearby_apartments = []

if st.button("🔍 Search Nearby Apartments"):

    nearby_series = location_df[
        location_df[selected_location] < radius * 1000
    ][selected_location].sort_values()

    if nearby_series.empty:
        st.warning("No apartments found within the selected radius.")
        st.session_state.nearby_apartments = []
    else:
        st.session_state.nearby_apartments = nearby_series.index.tolist()
        st.success(
            f"Found {len(st.session_state.nearby_apartments)} apartments within {radius} km"
        )

st.divider()

# --------------------------------------------------
# STEP 2: Select Apartment from Nearby List
# --------------------------------------------------
st.header("🏘️ Step 2: Select an Apartment")

if st.session_state.nearby_apartments:

    selected_apartment = st.selectbox(
        "Nearby Apartments",
        st.session_state.nearby_apartments
    )

    top_n = st.slider(
        "Number of similar apartments to recommend",
        min_value=3,
        max_value=10,
        value=5
    )

    if st.button("✨ Recommend Similar Apartments"):
        recommendations = recommend_properties(
            selected_apartment, top_n
        )

        st.subheader("🔍 Similar Apartments You May Like")

        for _, row in recommendations.iterrows():
            st.markdown(
                f"""
                **🏢 {row['PropertyName']}**  
                Similarity Score: `{row['SimilarityScore']:.2f}`  
                🔗 [View Apartment Listing]({row['Link']})
                """
            )
            st.divider()

        with st.expander("ℹ️ How are recommendations generated?"):
            st.write(
                """
                Recommendations are generated using a **hybrid similarity model**
                combining location distance, property features, and amenities.
                """
            )

else:
    st.info("Please search nearby apartments first.")

# --------------------------------------------------
# Footer
# --------------------------------------------------
# st.caption("Hybrid Recommendation Engine • Location & Feature Based ML")
