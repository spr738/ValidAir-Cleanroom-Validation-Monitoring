import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title='ValidAir | Cleanroom Monitor', layout='wide')
st.title('ValidAir — Cleanroom Environmental Monitor')
st.caption('Prototype dashboard • sample data is simulated')
base = Path(__file__).parent
df = pd.read_csv(base/'data/sensor_readings.csv', parse_dates=['timestamp'])
with st.sidebar:
    st.header('Monitoring limits')
    t_low, t_high = st.slider('Temperature band (°C)', 15.0, 30.0, (20.0, 24.0), 0.5)
    h_low, h_high = st.slider('Humidity band (%)', 20, 70, (35, 60), 1)
    p_min = st.number_input('Minimum differential pressure (Pa)', value=5.0, step=1.0)
    room = st.selectbox('Room', sorted(df.room.unique()))
view = df[df.room == room].copy()
view['temperature_status'] = view.temperature_c.apply(lambda x: 'OK' if t_low <= x <= t_high else 'ALARM')
view['humidity_status'] = view.humidity_pct.apply(lambda x: 'OK' if h_low <= x <= h_high else 'ALARM')
view['pressure_status'] = view.differential_pressure_pa.apply(lambda x: 'OK' if x >= p_min else 'ALARM')
view['overall_status'] = view[['temperature_status','humidity_status','pressure_status']].eq('OK').all(axis=1).map({True:'OK',False:'ALARM'})
a, b, c = st.columns(3)
a.metric('Latest temperature', f"{view.temperature_c.iloc[-1]:.1f} °C")
b.metric('Latest humidity', f"{view.humidity_pct.iloc[-1]:.0f} %")
c.metric('Latest pressure', f"{view.differential_pressure_pa.iloc[-1]:.1f} Pa")
st.subheader(f'{room} — environmental trends')
st.line_chart(view.set_index('timestamp')[['temperature_c','humidity_pct','differential_pressure_pa']])
exceptions = view[view.overall_status == 'ALARM']
st.subheader('Exceptions')
st.dataframe(exceptions[['timestamp','room','temperature_c','humidity_pct','differential_pressure_pa','overall_status']], use_container_width=True)
st.download_button('Download exception log', exceptions.to_csv(index=False).encode(), file_name='validair_exception_log.csv', mime='text/csv')