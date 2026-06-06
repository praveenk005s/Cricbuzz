import streamlit as st

def show():

    # =========================
    # HERO SECTION
    # =========================

    st.markdown("""
        <div style="
            background: linear-gradient(90deg,#0f172a,#1e293b);
            padding:30px;
            border-radius:15px;
            text-align:center;
            color:white;
        ">
            <h1 style="font-size:48px;">
                🏏 Cricbuzz LiveStats Dashboard
            </h1>

           
        </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # =========================
    # METRICS
    # =========================

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "🏏 Live Matches",
            "50+"
        )

    with col2:
        st.metric(
            "👨‍💻 Players",
            "500+"
        )

    with col3:
        st.metric(
            "📊 SQL Queries",
            "25+"
        )

    with col4:
        st.metric(
            "📈 Analytics",
            "Realtime"
        )

    st.markdown("---")

    # =========================
    # PROJECT OVERVIEW
    # =========================

    st.markdown("""
    ## 📌 Project Overview

    **Cricbuzz LiveStats** is a modern cricket analytics dashboard built using:

    - Python
    - Streamlit
    - MySQL
    - Cricbuzz API (RapidAPI)

    The dashboard provides:

    - 🏏 Live Match Scores
    - 📊 Player Statistics
    - 📈 Batting & Bowling Analysis
    - 🗄 Advanced SQL Analytics
    - ✏️ CRUD Operations
    """)

    st.markdown("---")

    # =========================
    # TECHNOLOGIES
    # =========================

    st.markdown("## 🧰 Tools & Technologies")

    tech1, tech2 = st.columns(2)

    with tech1:

        st.success("""
        ### Backend & Database

        - Python
        - MySQL
        - Pandas
        - Requests
        """)

    with tech2:

        st.info("""
        ### Frontend & API

        - Streamlit
        - Cricbuzz API
        - GitHub
        - VS Code
        """)

    st.markdown("---")

    # =========================
    # FEATURES
    # =========================

    st.markdown("## 🚀 Dashboard Features")

    feature1, feature2 = st.columns(2)

    with feature1:

        st.markdown("""
        ### 🏏 Match Center

        - Live Matches
        - Recent Matches
        - Upcoming Matches
        - Match Venue Details
        """)

    with feature2:

        st.markdown("""
        ### 📈 Player Analytics

        - Top Batters
        - Top Bowlers
        - Strike Rate Analysis
        - Batting Average Analysis
        """)

    st.markdown("---")

    # =========================
    # APPLICATION PAGES
    # =========================

    st.markdown("## 📂 Application Pages")

    page1, page2 = st.columns(2)

    with page1:

        st.markdown("""
        ### 🏠 Main Pages

        - Home
        - Live Matches
        - Top Player Stats
        """)

    with page2:

        st.markdown("""
        ### 🗄 Data Pages

        - SQL Analytics
        - CRUD Operations
        """)

    st.markdown("---")

    # =========================
    # WORKFLOW
    # =========================

    st.markdown("## ⚙️ Project Workflow")

    st.markdown("""
    1. Fetch live cricket data using Cricbuzz API  
    2. Store data into MySQL database  
    3. Process and analyze statistics using Pandas & SQL  
    4. Display insights through Streamlit dashboard  
    """)

    st.markdown("---")

    # =========================
    # FOOTER
    # =========================

    st.info(
        "📌 Use the sidebar to navigate between different pages."
    )

    st.success(
        "✅ Cricbuzz LiveStats Dashboard Loaded Successfully"
    )