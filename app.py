import streamlit as st
import pandas as pd
from signal_service import get_signals, color_signal, GROUP_MAP
from time_close import waktu_ke_close

st.set_page_config(layout="wide")

st.sidebar.title("Settings")

day = st.sidebar.slider("Days", 5, 30, 10)

selected_groups = st.sidebar.multiselect(
    "Select Data Groups",
    options=list(GROUP_MAP.keys()),
    default=["GOLD", "MAJOR", "CRYPTO"]
)

df = get_signals(day, selected_groups)

st.title("🔥 Financial Market NR4 & NR7 Signals")
styled = df.style.applymap(color_signal)
st.dataframe(df.style.applymap(color_signal), use_container_width=True, height=800)
st.markdown("**Keterangan :**")
st.text(waktu_ke_close('forex'))
st.text(waktu_ke_close('crypto'))

