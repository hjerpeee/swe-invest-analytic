import streamlit as st
import yfinance as yf
import pandas as pd

st.set_page_config(
    page_title="SWE INVEST ANALYTIC",
    page_icon="📈"
)

st.title("🇸🇪 SWE INVEST ANALYTIC")
st.write("Smartare investeringar genom statistik")

st.subheader("📊 Marknadsanalys")

aktier = {
    "Investor B": "INVE-B.ST",
    "Volvo B": "VOLV-B.ST",
    "Microsoft": "MSFT",
    "Apple": "AAPL",
    "Nvidia": "NVDA"
}

val = st.selectbox(
    "Välj aktie",
    list(aktier.keys())
)

period = st.selectbox(
    "Historik",
    ["5y", "10y", "15y"]
)

if st.button("Analysera aktien"):

    with st.spinner("Hämtar börsdata..."):

        data = yf.download(
            aktier[val],
            period=period,
            auto_adjust=True,
            progress=False
        )

    if data.empty:
        st.error("Kunde inte hämta börsdata.")
    else:
        kurser = data["Close"].squeeze()
        st.line_chart(kurser)

        st.subheader("📅 Månadsstatistik")

        manad = kurser.resample("ME").last()
        avkastning = manad.pct_change().dropna()

        statistik = pd.DataFrame({
            "Månad": avkastning.index.month,
            "Avkastning": avkastning.values
        })

        resultat = statistik.groupby("Månad").agg(
            Snitt=("Avkastning", "mean"),
            Positiva=("Avkastning", lambda x: (x > 0).mean()),
            Antal=("Avkastning", "count")
        )

        st.dataframe(
            resultat.style.format({
                "Snitt": "{:.1%}",
                "Positiva": "{:.0%}"
            })
        )

st.caption(
    "Historisk avkastning garanterar inte framtida resultat."
)
