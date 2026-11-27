import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title='DashCovid', layout='wide')
st.title('Um Dashboard com dados de Covid - Segundo a OMS')

df = pd.read_csv('WHO_time_series.csv')

df['Date_reported'] = pd.to_datetime(df['Date_reported'])

#letra b
fig1 = px.line(df, x = 'Date_reported', y = 'Cumulative_cases', 
               color='Country', title = 'Dados de covid no mundo')
fig1.update_layout(xaxis_title = 'Data', yaxis_title='Número de Casos')
fig1.show()

filtro = df.query('(Country == "Brazil" or Country == "United States of America" or Country == "India") and Date_reported == "2020-07-31"')

fig2 = px.pie(filtro, values = "Cumulative_deaths", names = "Country", 
              title = "Mortes Acumuladas")
fig2.show()

st.plotly_chart(fig1, use_container_width=True)
st.plotly_chart(fig2, use_container_width=True)
