import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.write("Hello, Streamlit!")

st.title("EDA Titanic Dataset")  

# Cargar el dataset desde GitHub (raw link)
df = pd.read_csv("https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv")

# Mostrar los datos en tabla
st.header("carga de datos del Dataset")
st.dataframe(df)

st.subheader("informacion basica")
col1,col2,col3=st.columns(3)
col1.metric("Numero de filas", df.shape[0])
col2.metric("Numero de columnas", df.shape[1])
col3.metric("nulos totales", df.isnull().sum().sum())

st.subheader("valores nulos")
st.write(df.isnull().sum())

st.subheader("descripcion estadistica")
st.write(df.describe())

st.subheader("Visualizaciones")

with st.expander("Distribucion de las  Edades"):
    fig, ax = plt.subplots()
    sns.histplot(df['Age'].dropna(), kde=True, ax=ax)
    st.pyplot(fig)
    
   