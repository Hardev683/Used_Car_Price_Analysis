
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from scipy import stats

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AutoInsights | Used Car Analysis",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.stApp {
    background-color: #101827;
    color: #f8fafc;
}

[data-testid="stSidebar"] {
    background-color: #172235;
}

h1, h2, h3 {
    color: #f8fafc !important;
}

p, label {
    color: #cbd5e1;
}

div[data-testid="stMetric"] {
    background-color: #1e293b;
    padding: 15px;
    border-radius: 10px;
    border: 1px solid #334155;
}

.stButton button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# SIDEBAR NAVIGATION
# ==================================================

st.sidebar.title("🚗 AutoInsights")
st.sidebar.caption("Used Car Price Analysis")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Car Explorer",
        "Price Analysis",
        "Engine Analysis",
        "Statistical Analysis",
        "Dataset Explorer"
    ]
)

st.sidebar.markdown("---")


# ==================================================
# CSV FILE UPLOAD
# ==================================================

st.sidebar.subheader("📁 Upload Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Upload Automobile CSV",
    type=["csv"]
)


# ==================================================
# DATA LOADING AND PROCESSING
# ==================================================

@st.cache_data
def load_data(file_bytes):

    from io import BytesIO

    df = pd.read_csv(BytesIO(file_bytes))

    columns = [
        "symboling",
        "normalized_losses",
        "make",
        "fuel_type",
        "aspiration",
        "num_of_doors",
        "body_style",
        "drive_wheels",
        "engine_location",
        "wheel_base",
        "length",
        "width",
        "height",
        "curb_weight",
        "engine_type",
        "num_of_cylinders",
        "engine_size",
        "fuel_system",
        "bore",
        "stroke",
        "compression_ratio",
        "horsepower",
        "peak_rpm",
        "city_mpg",
        "highway_mpg",
        "price"
    ]

    if len(df.columns) != 26:
        raise ValueError(
            "Invalid dataset. Expected exactly 26 columns."
        )

    df.columns = columns

    df.replace("?", np.nan, inplace=True)

    numeric_cols = [
        "symboling",
        "normalized_losses",
        "wheel_base",
        "length",
        "width",
        "height",
        "curb_weight",
        "engine_size",
        "bore",
        "stroke",
        "compression_ratio",
        "horsepower",
        "peak_rpm",
        "city_mpg",
        "highway_mpg",
        "price"
    ]

    for col in numeric_cols:

        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

    for col in [
        "make",
        "fuel_type",
        "aspiration",
        "num_of_doors",
        "body_style",
        "drive_wheels",
        "engine_location",
        "engine_type",
        "num_of_cylinders",
        "fuel_system"
    ]:

        df[col] = df[col].astype("string").str.strip()

    return df


# ==================================================
# CHECK CSV UPLOAD
# ==================================================

if uploaded_file is None:

    st.title("🚗 Welcome to AutoInsights")

    st.markdown(
        "### Used Car Price Analysis Dashboard"
    )

    st.info(
        "Please upload your automobile CSV dataset "
        "using the upload option in the sidebar."
    )

    st.markdown("""
    #### What can you explore?

    - 📊 Automobile price analysis
    - 🚘 Car brand comparisons
    - ⚙️ Engine performance analysis
    - 📈 Statistical analysis
    - 📁 Dataset exploration
    """)

    st.stop()


try:

    df = load_data(uploaded_file.getvalue())

    st.sidebar.success("Dataset uploaded successfully!")

except Exception as e:

    st.error(f"Dataset Error: {e}")
    st.stop()


# ==================================================
# COMMON VALID DATA
# ==================================================

valid = df.dropna(subset=["price"])

if valid.empty:

    st.error(
        "Your dataset does not contain valid car prices."
    )

    st.stop()


# ==================================================
# DASHBOARD
# ==================================================

if page == "Dashboard":

    st.title("🚘 Used Car Analytics Dashboard")

    st.write(
        "Explore automobile prices, specifications "
        "and market trends through interactive analytics."
    )

    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Cars",
        len(df)
    )

    col2.metric(
        "Car Brands",
        df["make"].nunique()
    )

    col3.metric(
        "Average Price",
        f"${valid['price'].mean():,.0f}"
    )

    col4.metric(
        "Highest Price",
        f"${valid['price'].max():,.0f}"
    )

    st.markdown("---")

    left, right = st.columns(2)

    with left:

        st.subheader("Average Price by Brand")

        brand_price = (
            valid.groupby("make", observed=True)["price"]
            .mean()
            .sort_values(ascending=False)
            .reset_index()
        )

        fig = px.bar(
            brand_price,
            x="make",
            y="price",
            color="price",
            title="Average Automobile Prices"
        )

        fig.update_layout(
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        st.subheader("Price Distribution")

        fig = px.histogram(
            valid,
            x="price",
            nbins=25,
            color_discrete_sequence=["#3b82f6"],
            title="Car Price Distribution"
        )

        fig.update_layout(
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.subheader("Dataset Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True
    )


# ==================================================
# CAR EXPLORER
# ==================================================

elif page == "Car Explorer":

    st.title("🔍 Car Explorer")

    st.write(
        "Search and filter automobiles based on "
        "their specifications and prices."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        brands = st.multiselect(
            "Select Brand",
            sorted(df["make"].dropna().unique())
        )

    with col2:

        fuel = st.multiselect(
            "Fuel Type",
            sorted(df["fuel_type"].dropna().unique())
        )

    with col3:

        body = st.multiselect(
            "Body Style",
            sorted(df["body_style"].dropna().unique())
        )

    min_price = int(valid["price"].min())
    max_price = int(valid["price"].max())

    if min_price == max_price:
        price_range = (min_price, max_price)
        st.info(f"Available price: ${min_price:,}")
    else:
        price_range = st.slider(
            "Price Range ($)",
            min_value=min_price,
            max_value=max_price,
            value=(min_price, max_price)
        )

    filtered = valid.copy()

    if brands:

        filtered = filtered[
            filtered["make"].isin(brands)
        ]

    if fuel:

        filtered = filtered[
            filtered["fuel_type"].isin(fuel)
        ]

    if body:

        filtered = filtered[
            filtered["body_style"].isin(body)
        ]

    filtered = filtered[
        filtered["price"].between(*price_range)
    ]

    st.success(
        f"{len(filtered)} automobiles found"
    )

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="📥 Download Filtered Data",
        data=filtered.to_csv(index=False),
        file_name="filtered_cars.csv",
        mime="text/csv"
    )


# ==================================================
# PRICE ANALYSIS
# ==================================================

elif page == "Price Analysis":

    st.title("📊 Automobile Price Analysis")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Car Price Boxplot")

        fig = px.box(
            valid,
            y="price",
            title="Price Distribution"
        )

        fig.update_layout(
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.subheader("Price by Fuel Type")

        fuel_data = valid.dropna(
            subset=["fuel_type"]
        )

        fig = px.histogram(
            fuel_data,
            x="price",
            color="fuel_type",
            title="Fuel Type vs Price"
        )

        fig.update_layout(
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.subheader("Average Price by Drive Wheels")

    drive_data = valid.dropna(
        subset=["drive_wheels"]
    )

    drive_price = (
        drive_data.groupby(
            "drive_wheels",
            observed=True
        )["price"]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        drive_price,
        x="drive_wheels",
        y="price",
        color="drive_wheels",
        title="Drive Wheels vs Average Price"
    )

    fig.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Price Categories")

    price_categories = valid.copy()

    if price_categories["price"].nunique() >= 3:

        price_categories["price_category"] = pd.qcut(
            price_categories["price"],
            q=3,
            labels=["Low", "Medium", "High"],
            duplicates="drop"
        )

        category_count = (
            price_categories["price_category"]
            .value_counts()
            .reset_index()
        )

        category_count.columns = [
            "Category",
            "Count"
        ]

        fig = px.pie(
            category_count,
            names="Category",
            values="Count",
            title="Cars by Price Category",
            hole=0.45
        )

        fig.update_layout(
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.info(
            "At least three distinct prices are required "
            "for price categorization."
        )


# ==================================================
# ENGINE ANALYSIS
# ==================================================

elif page == "Engine Analysis":

    st.title("⚙️ Engine Performance Analysis")

    st.write(
        "Understand how engine specifications "
        "are associated with automobile prices."
    )

    valid_engine = df.dropna(
        subset=[
            "engine_size",
            "price",
            "horsepower"
        ]
    )

    if valid_engine.empty:

        st.warning(
            "Not enough engine data for analysis."
        )

    else:

        col1, col2 = st.columns(2)

        with col1:

            fig = px.scatter(
                valid_engine,
                x="engine_size",
                y="price",
                color="fuel_type",
                hover_data=["make", "horsepower"],
                trendline="ols",
                title="Engine Size vs Car Price"
            )

            fig.update_layout(
                template="plotly_dark"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:

            fig = px.scatter(
                valid_engine,
                x="horsepower",
                y="price",
                color="fuel_type",
                title="Horsepower vs Car Price"
            )

            fig.update_layout(
                template="plotly_dark"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.subheader("Engine Statistics")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Average Engine Size",
            f"{valid_engine['engine_size'].mean():.1f}"
        )

        col2.metric(
            "Average Horsepower",
            f"{valid_engine['horsepower'].mean():.1f}"
        )

        correlation = valid_engine[
            "engine_size"
        ].corr(
            valid_engine["price"]
        )

        col3.metric(
            "Engine-Price Correlation",
            f"{correlation:.3f}"
        )


# ==================================================
# STATISTICAL ANALYSIS
# ==================================================

elif page == "Statistical Analysis":

    st.title("📈 Statistical Analysis")

    st.subheader(
        "Honda vs Subaru Price Comparison"
    )

    honda = valid.loc[
        valid["make"].str.lower() == "honda",
        "price"
    ].dropna()

    subaru = valid.loc[
        valid["make"].str.lower() == "subaru",
        "price"
    ].dropna()

    col1, col2 = st.columns(2)

    col1.metric(
        "Honda Average Price",
        f"${honda.mean():,.2f}"
        if not honda.empty else "N/A"
    )

    col2.metric(
        "Subaru Average Price",
        f"${subaru.mean():,.2f}"
        if not subaru.empty else "N/A"
    )

    if len(honda) >= 2 and len(subaru) >= 2:

        f_stat, p_value = stats.f_oneway(
            honda,
            subaru
        )

        st.markdown("### ANOVA Test Results")

        col1, col2 = st.columns(2)

        col1.metric(
            "F-Statistic",
            f"{f_stat:.4f}"
        )

        col2.metric(
            "P-Value",
            f"{p_value:.6f}"
        )

        if p_value < 0.05:

            st.success(
                "A statistically significant difference "
                "between the average prices was detected."
            )

        else:

            st.info(
                "No statistically significant difference "
                "between the average prices was detected."
            )

        st.caption(
            "Significance level: 0.05. "
            "ANOVA does not establish causation."
        )

    else:

        st.warning(
            "At least two valid price records for each "
            "brand are required to perform ANOVA."
        )

    st.subheader("Brand Price Comparison")

    fig = px.box(
        valid,
        x="make",
        y="price",
        color="make",
        title="Price Distribution Across Brands"
    )

    fig.update_layout(
        template="plotly_dark",
        showlegend=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ==================================================
# DATASET EXPLORER
# ==================================================

elif page == "Dataset Explorer":

    st.title("📁 Dataset Explorer")

    st.write(
        "Explore automobile records and statistical summaries."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Rows",
        df.shape[0]
    )

    col2.metric(
        "Total Columns",
        df.shape[1]
    )

    col3.metric(
        "Missing Values",
        int(df.isna().sum().sum())
    )

    st.markdown("---")

    st.subheader("Complete Dataset")

    st.dataframe(
        df,
        use_container_width=True
    )

    st.subheader("Missing Values Analysis")

    missing = (
        df.isna()
        .sum()
        .reset_index()
    )

    missing.columns = [
        "Column",
        "Missing Values"
    ]

    fig = px.bar(
        missing,
        x="Column",
        y="Missing Values",
        title="Missing Values by Column"
    )

    fig.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Statistical Summary")

    st.dataframe(
        df.describe(),
        use_container_width=True
    )

    st.download_button(
        label="📥 Download Complete Dataset",
        data=df.to_csv(index=False),
        file_name="automobile_dataset.csv",
        mime="text/csv"
    )


# ==================================================
# FOOTER
# ==================================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#94a3b8;">
        🚗 AutoInsights | Used Car Price Analysis
        <br>
        Developed by Hardev Jagani
    </div>
    """,
    unsafe_allow_html=True
)
