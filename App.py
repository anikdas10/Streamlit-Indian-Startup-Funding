import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(layout="wide" , page_title="Startup Analysis")
df = pd.read_csv("./assets/startup_clean .csv")

def load_investor_details(investor):
    st.title(investor)
    # load the last 5 investments
    last5_df = df[df["investors"].str.contains(investor)][
        ["date", "startup", "vertical", "location", "round", "amount"]
    ].head()
    st.subheader("Most recent investments")
    st.dataframe(last5_df)
    col1 , col2 = st.columns(2)
    # biggest investments
    with col1:
        big_series = (
            df[df["investors"].str.contains(investor)]
            .groupby("startup")["amount"]
            .sum()
            .sort_values(ascending=False)
            .head()
        )
        st.subheader("Biggest Investments")
        fig, ax = plt.subplots()
        ax.bar(big_series.index, big_series.values)
        st.pyplot(fig)

    with col2:
        vertical_series = (
            df[df["investors"].str.contains(investor)]
            .groupby("vertical")["amount"]
            .sum()
        )
        st.subheader("Sectors Invested in")
        fig, ax1 = plt.subplots()
        ax1.pie(vertical_series, labels=vertical_series.index, autopct="%0.01f%%")
        st.pyplot(fig)

    col3 , col4 = st.columns(2)
    with col3:
        vertical_series = df[df["investors"].str.contains(investor)].groupby("location")["amount"].sum()
        st.subheader("city Invested in")
        fig, ax1 = plt.subplots()
        ax1.pie(vertical_series, labels=vertical_series.index, autopct="%0.01f%%")
        st.pyplot(fig)

    with col4:
        vertical_series = df[df["investors"].str.contains(investor)].groupby("round")["amount"].sum()
        st.subheader("Investment Type")
        fig, ax1 = plt.subplots()
        ax1.pie(vertical_series, labels=vertical_series.index, autopct="%0.01f%%")
        st.pyplot(fig)

    year_Series = (
        df[df["investors"].str.contains(investor)].groupby("year")["amount"].sum()
    )
    st.subheader("Investment Type")
    fig2, ax2 = plt.subplots()
    ax2.plot(year_Series.index, year_Series.values)
    st.pyplot(fig2)


st.sidebar.title("Startup Funding Analysis")

option = st.sidebar.selectbox("Select one",["Overall Analysis" ,"Startup","Investor" ])

if option == "Overall Analysis":
    st.title("Overall Analysis")
elif option == "Startup":
    st.sidebar.selectbox("Select Startup", sorted(df["startup"].unique().tolist()))
    st.sidebar.button("Find Startup Details")
    st.title("Startup Analysis")
else:
    st.title("Investor Analysis")
    investor_name = st.sidebar.selectbox(option, sorted(set(df["investors"].str.split(",").sum())))

    btn2 = st.sidebar.button("Find Investor Details")

    if btn2:
        load_investor_details(investor_name)
