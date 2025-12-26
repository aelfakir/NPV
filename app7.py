import streamlit as st
from blockchain import Blockchain

# Initialize the blockchain in the user's session so it doesn't reset on every click
if 'finance_chain' not in st.session_state:
    st.session_state.finance_chain = Blockchain()

st.set_page_config(page_title="NPV Ledger", layout="wide")
st.title("🔗 Financial NPV Blockchain")
st.markdown("Record immutable Net Present Value calculations on a private ledger.")

# --- SIDEBAR INPUTS ---
with st.sidebar:
    st.header("New NPV Entry")
    rate = st.number_input("Discount Rate (e.g., 0.10 for 10%)", value=0.10, step=0.01)
    initial_inv = st.number_input("Initial Investment ($)", value=1000.0, step=100.0)
    cash_flows_raw = st.text_input("Future Cash Flows (comma separated)", "400, 500, 600")
    
    if st.button("Add Calculation to Block"):
        # Convert string input to list of floats
        try:
            cash_flows = [float(x.strip()) for x in cash_flows_raw.split(",")]
            
            # 1. Perform Calculation
            npv_val = st.session_state.finance_chain.calculate_npv(rate, initial_inv, cash_flows)
            
            # 2. Prepare Data Payload
            data = {
                "rate": rate,
                "initial_investment": initial_inv,
                "cash_flows": cash_flows,
                "npv_result": npv_val
            }
            
            # 3. Mine Block
            prev_block = st.session_state.finance_chain.get_previous_block()
            st.session_state.finance_chain.create_block(
                proof=100, 
                previous_hash=prev_block['hash'], 
                data=data
            )
            st.success(f"Block added! NPV: ${npv_val}")
        except ValueError:
            st.error("Please enter valid numbers for cash flows.")

# --- MAIN DISPLAY ---
# Integrity Check
if st.session_state.finance_chain.is_chain_valid():
    st.sidebar.success("✅ Chain Integrity Verified")
else:
    st.sidebar.error("🚨 Chain Broken! Data Tampered.")

st.header("Block Explorer")
for block in reversed(st.session_state.finance_chain.chain):
    with st.expander(f"📦 Block Index: {block['index']} (Hash: {block['hash'][:12]}...)"):
        c1, c2 = st.columns(2)
        with c1:
            st.caption("Current Hash (This Block's Fingerprint)")
            st.code(block['hash'], language='text')
        with c2:
            st.caption("Previous Hash (Link to Ancestor)")
            st.code(block['previous_hash'], language='text')
        
        st.write("**Financial Record:**")
        st.json(block['data'])
        st.write(f"*Timestamp: {block['timestamp']}*")
