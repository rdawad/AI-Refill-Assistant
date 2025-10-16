
import streamlit as st
import requests, os, time

st.set_page_config(page_title='Pharmacist Queue', layout='wide')
st.title('Pharmacist Escalation Queue (POC)')

# For POC, we will call the mock API's REFILL_DB via a simple endpoint (not implemented) - instead we'll simulate entries.
st.markdown("This is a simple pharmacist UI for reviewing escalations created during the POC. In production, this would connect to the escalation DB.")

if 'escalations' not in st.session_state:
    st.session_state['escalations'] = [
        {'escalation_id': 'ESC-aaaa', 'rx_number': 'RX1002', 'reason': 'No refills left', 'context': 'User requested refill but refills_left == 0', 'status':'open'},
        {'escalation_id': 'ESC-bbbb', 'rx_number': 'RX1003', 'reason': 'Controlled substance', 'context': 'Controlled substance refill requested', 'status':'open'}
    ]

for e in st.session_state['escalations']:
    with st.expander(f"Escalation {e['escalation_id']} - {e['rx_number']} - {e['status']}"):
        st.write("Reason:", e['reason'])
        st.write("Context:", e['context'])
        cols = st.columns([1,1,1])
        if cols[0].button("Approve", key=e['escalation_id'] + '_approve'):
            e['status'] = 'approved'
            st.success("Approved")
        if cols[1].button("Reject", key=e['escalation_id'] + '_reject'):
            e['status'] = 'rejected'
            st.warning("Rejected")
        if cols[2].button("Add note", key=e['escalation_id'] + '_note'):
            e['status'] = 'noted'
            st.info("Note added (POC)")
