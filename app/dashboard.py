import plotly.express as px
import streamlit as st

def show_temperature_chart(df):
    fig = px.line(df, y='temperature')
    st.plotly_chart(fig)