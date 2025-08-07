import streamlit as st
import pandas as pd

df = pd.read_csv("./assets/startup_funding.csv")
df["Investors Name"] = df["Investors Name"].fillna("Undisclosed")
# st.dataframe(df)
st.sidebar.title("Startup Funding Analysis")

option = st.sidebar.selectbox("Select one",["Overall Analysis" ,"Startup","Investor" ])

if option == "Overall Analysis":
    st.title("Overall Analysis")
elif option == "Startup":
    st.sidebar.selectbox("Select Startup", sorted(df["Startup Name"].unique().tolist()))
    st.sidebar.button("Find Startup Details")
    st.title("Startup Analysis")
else:
    st.sidebar.selectbox(option, sorted(df["Investors Name"].unique().tolist()))
    st.sidebar.button("Find Investor Details")
    st.title("Investor Analysis")
