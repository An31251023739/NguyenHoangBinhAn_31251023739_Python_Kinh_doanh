import streamlit as st
import pandas as pd
from pathlib import Path
sm = pd.read_csv(Path(__file__).resolve().parent / '../data/supermarket_sales.csv', parse_dates=['ngay'])
st.title('Dashboard siêu thị')
tp = st.multiselect('Thành phố', sm['thanh_pho'].unique(), default=list(sm['thanh_pho'].unique()))
nh = st.multiselect('Nhóm hàng', sm['nhom_hang'].unique(), default=list(sm['nhom_hang'].unique()))
df = sm[sm['thanh_pho'].isin(tp) & sm['nhom_hang'].isin(nh)]
st.metric('Doanh thu (nghìn đồng)', round(df['tong_tien'].sum(),2))
st.metric('Lợi nhuận (nghìn đồng)', round(df['loi_nhuan_gop'].sum(),2))
st.line_chart(df.set_index('ngay')['tong_tien'].resample('ME').sum())
