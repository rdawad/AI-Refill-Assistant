
import streamlit as st
import requests, os, time

st.set_page_config(page_title='Prescription Assistant POC', layout='centered')
st.title('AI Prescription & Refill Assistant (POC) - Patient Chat')

API_BASE = os.getenv('BACKEND_API', 'http://localhost:8000')

if 'messages' not in st.session_state:
    st.session_state['messages'] = []

def send(msg):
    st.session_state['messages'].append({'role':'user','text':msg})
    payload = {'session_id':'demo_session_1', 'text': msg}
    try:
        r = requests.post(f"{API_BASE}/chat", json=payload, timeout=10)
        if r.status_code == 200:
            data = r.json()
            st.session_state['messages'].append({'role':'assistant','text': data.get('answer')})
        else:
            st.session_state['messages'].append({'role':'assistant','text': f'Error from backend: {r.status_code} - {r.text}'})
    except Exception as e:
        st.session_state['messages'].append({'role':'assistant','text': f'Failed to contact backend: {e}'})

with st.form('input'):
    user_input = st.text_input('Ask about a prescription or medication (e.g., "When can I refill RX1001?")')
    submitted = st.form_submit_button('Send')
    if submitted and user_input:
        send(user_input)

for m in st.session_state['messages']:
    if m['role'] == 'user':
        st.markdown(f"**You:** {m['text']}")
    else:
        st.markdown(f"**Assistant:** {m['text']}")
