import streamlit as st
from blockchain import Blockchain

# Initialize session state for the blockchain
if 'finance_chain' not in st.session_state:
    st.session_state.finance_chain = Blockchain()

st.title("🔗 Financial NPV Blockchain")

with st.sidebar:
    st.header("Input Financial Data")
    rate = st.number_input("Discount Rate (e.g., 0.1 for 10%)", value=0.1)
    initial_inv = st.number_input("Initial Investment", value=1000.0)
    cash_flows_raw = st.text_input("Cash Flows (comma separated)", "400, 400, 400")
    
    if st.button("Calculate & Mine Block"):
        cash_flows = [float(x.strip()) for x in cash_flows_raw.split(",")]
        npv_result = st.session_state.finance_chain.calculate_npv(rate, initial_inv, cash_flows)
        
        data = {
            "rate": rate,
            "initial_investment": initial_inv,
            "cash_flows": cash_flows,
            "npv": npv_result
        }
        
        previous_block = st.session_state.finance_chain.get_previous_block()
        previous_hash = st.session_state.finance_chain.hash(previous_block)
        st.session_state.finance_chain.create_block(proof=100, previous_hash=previous_hash, data=data)
        st.success(f"NPV Calculated: {npv_result}. Block added to chain!")

# Display the Blockchain
st.header("Ledger History")
for block in reversed(st.session_state.finance_chain.chain):
    with st.expander(f"Block #{block['index']} - Hash: {block['previous_hash'][:10]}..."):
        st.json(block)