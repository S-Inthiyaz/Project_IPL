import streamlit as st

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="IPL Analytics Dashboard",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# LOAD CUSTOM CSS
# ==========================================

def local_css(file_name):
    with open(file_name) as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

local_css("style.css")

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.image(
    "https://1000logos.net/wp-content/uploads/2022/08/Indian-Premier-League-Logo.png",
    width=180
)

st.sidebar.title("🏏 IPL Analytics")

st.sidebar.markdown("---")

st.sidebar.success(
    """
    ### Navigation

    Use the sidebar to explore:

    ✅ Home

    ✅ Dashboard

    ✅ Team Analysis

    ✅ Player Analysis

    ✅ Batting Analysis

    ✅ Bowling Analysis

    ✅ Venue Analysis

    ✅ Season Analysis
    """
)

st.sidebar.markdown("---")

st.sidebar.info(
    """
    **Dataset**

    Ball by Ball IPL Data

    Seasons : 2008 - 2021

    Matches : 849

    Deliveries : 201,416
    """
)

# ==========================================
# MAIN PAGE
# ==========================================

st.markdown(
    """
    <div class='hero'>

    <h1>🏏 IPL Analytics Dashboard</h1>

    <h3>Interactive Data Analysis using Streamlit & Plotly</h3>

    <p>
    Explore team performance, player statistics,
    batting insights, bowling analysis,
    venue records and season trends.
    </p>

    </div>
    """,
    unsafe_allow_html=True
)

st.write("")

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown(
        """
        <div class='card'>

        <h2>📊 Dashboard</h2>

        <p>
        Overall IPL statistics and KPIs.
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

with col2:

    st.markdown(
        """
        <div class='card'>

        <h2>🏏 Team Analysis</h2>

        <p>
        Team wins, venues and trends.
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

with col3:

    st.markdown(
        """
        <div class='card'>

        <h2>👤 Player Analysis</h2>

        <p>
        Top players and performance.
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

st.write("")

st.markdown("---")

st.header("🚀 Features")

feature1, feature2 = st.columns(2)

with feature1:

    st.markdown(
        """
### ✔ Interactive Dashboard

- KPIs

- Plotly Charts

- Filters

- Responsive Layout

- Team Insights

- Player Statistics

- Venue Performance

- Season Analysis
"""
    )

with feature2:

    st.markdown(
        """
### ✔ Technologies Used

- Python

- Pandas

- NumPy

- Streamlit

- Plotly

- Matplotlib

- Data Visualization

- Exploratory Data Analysis
"""
    )

st.markdown("---")

st.success(
    """
### 📌 Instructions

Use the pages available in the left sidebar.

Each page contains interactive visualizations
generated directly from the IPL ball-by-ball dataset.
"""
)

st.markdown("---")

st.markdown(
    """
<center>

Made with ❤️ using Streamlit & Plotly

</center>
""",
    unsafe_allow_html=True
)