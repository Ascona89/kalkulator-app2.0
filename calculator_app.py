{\rtf1\ansi\ansicpg1252\cocoartf2865
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww28400\viewh18000\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 import streamlit as st\
\
st.set_page_config(page_title="Kalkulation \'96 Competitor vs. OYY", page_icon="\uc0\u55357 \u56502 ", layout="centered")\
\
st.title("\uc0\u55357 \u56502  Kalkulation \'96 Competitor vs. OYY")\
\
st.markdown("Diese Kalkulation vergleicht die monatlichen Kosten eines Mitbewerbers mit den OYY-Kosten.")\
\
st.header("\uc0\u55357 \u56549  Eingaben")\
\
# Eingabefelder\
revenue = st.number_input("Revenue on platform (\'80)", min_value=0.0, step=100.0, value=1000.0)\
commission_percent = st.number_input("Commission in %", min_value=0.0, step=0.5, value=14.0)\
average_order_value = st.number_input("Average order value (\'80)", min_value=0.0, step=1.0, value=35.0)\
service_fee = st.number_input("Service fee (\'80)", min_value=0.0, step=0.01, value=0.69)\
\
# Zus\'e4tzliche Eingaben\
otf = st.number_input("OTF (\'80)", min_value=0.0, step=10.0, value=0.0)\
mrr = st.number_input("MRR (\'80)", min_value=0.0, step=10.0, value=0.0)\
\
# Dropdown f\'fcr Vertragsl\'e4nge\
contract_length = st.selectbox("Contract length (Monate)", options=[12, 24], index=0)\
\
# --- Berechnungen ---\
total_orders = 0 if average_order_value == 0 else revenue / average_order_value\
online_payment = total_orders * 0.7\
commission_per_month = revenue * (commission_percent / 100)\
transaction_fee = online_payment * service_fee\
total_cost = commission_per_month + transaction_fee\
transaction = (revenue * 0.7 / 5) * 0.35\
cost_oyy_monthly = mrr + transaction\
saving_monthly = total_cost - cost_oyy_monthly\
saving_over_contract = saving_monthly * contract_length\
\
# --- Ergebnisse anzeigen ---\
st.header("\uc0\u55357 \u56522  Ergebnisse")\
\
col1, col2 = st.columns(2)\
col1.metric("Total Orders", f"\{total_orders:,.0f\}")\
col2.metric("Online Payments (70%)", f"\{online_payment:,.0f\}")\
\
st.metric("Commission per Month (\'80)", f"\{commission_per_month:,.2f\}")\
st.metric("Transaction Fee (\'80)", f"\{transaction_fee:,.2f\}")\
st.metric("Total Cost (\'80)", f"\{total_cost:,.2f\}")\
st.metric("OYY Monthly Cost (\'80)", f"\{cost_oyy_monthly:,.2f\}")\
st.metric("Saving Monthly (\'80)", f"\{saving_monthly:,.2f\}")\
st.metric("Saving over Contract Length (\'80)", f"\{saving_over_contract:,.2f\}")\
\
st.info("Alle Werte basieren auf deinen Eingaben. Die Ergebnisse werden nicht gespeichert.")\
}