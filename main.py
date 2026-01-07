import requests
import streamlit as st

base_url = "https://metbank-be-1.vercel.app"

st.header('MET Bank')
 
 
tabs = st.tabs(['Accounts', 'Transactions'])
 
@st.dialog('Transfer Amount')
def transact():
    src_acc = st.text_input('Source Account No.')
    dest_acc = st.text_input('dest. Account No. ')
    amount = st.text_input('Enter Amount')
    btn = st.button('Transfer', type='primary', use_container_width=True)
    if btn:
        res = requests.post(base_url + f'/transactions?source={src_acc}&dest={dest_acc}&amount={amount}')
        st.rerun()
 
btn1 = st.button('Transfer Amount', type='primary')
 
if btn1:
    transact()
with tabs[0]:
    res = requests.get(base_url + '/accounts')
    accounts = res.json()
    st.data_editor(accounts)
 
with tabs[1]:
    res1 = requests.get(base_url + '/transactions')
    transactions = res1.json()
    st.data_editor(transactions)