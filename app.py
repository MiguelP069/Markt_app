import streamlit as st

st.set_page_config(
    page_title="M.A.R.K.T.",
    page_icon="📊",
    layout="wide"
)

st.sidebar.title("📂 Navigation")
page = st.sidebar.radio(
    "Wähle eine Sektion:",
    ["🏠 Home", "📈 ETFs", "📊 Aktien", "💰 Krypto"]
)

if page == "🏠 Home":
    st.title("📊 Willkommen bei M.A.R.K.T.")
    st.write("""
    Deine persönliche Trading- und Lern-App.  
    Hier kannst du langfristig:
    - ETFs vergleichen
    - Aktien analysieren
    - Krypto beobachten
    - Wissen sammeln und Strategien aufbauen
    """)
    st.info("👉 Dies ist die erste Version deiner App. Inhalte folgen!")

elif page == "📈 ETFs":
    st.header("📈 ETFs Übersicht")
    st.write("Hier kannst du später deine ETF-Strategien anlegen und vergleichen.")

elif page == "📊 Aktien":
    st.header("📊 Aktien Übersicht")
    st.write("Hier kommt später dein Aktien-Screener hin.")

elif page == "💰 Krypto":
    st.header("💰 Krypto Übersicht")
    st.write("Hier wirst du deine Coins verfolgen und Infos sammeln können.")
0

