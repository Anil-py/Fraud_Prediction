import streamlit as st
import pandas as pd
import joblib

# 1. Load the model
@st.cache_resource
def load_model():
    return joblib.load('fraud_model_xgboost.pkl')

model = load_model()

# 2. Initialize the "Bank Database"
if 'orig_balance' not in st.session_state:
    st.session_state.orig_balance = 100000.0
if 'dest_balance' not in st.session_state:
    st.session_state.dest_balance = 500.0    

# --- ADMIN SIDEBAR ---
st.sidebar.header("Admin Controls")
st.sidebar.markdown("Use this panel to reset the testing environment.")
if st.sidebar.button("🔄 Reset Account Balances"):
    st.session_state.orig_balance = 100000.0  # Increased to $100,000
    st.session_state.dest_balance = 500.0
    # Force a rerun so the main screen updates immediately
    st.rerun()

st.title("Live Banking Core: Fraud Monitor 🛡️")

# We create an "empty" placeholder here. 
# This allows us to update the banner later without restarting the whole app!
balance_banner = st.empty()
balance_banner.info(f"🏦 **Live Account Balances** | Sender: **${st.session_state.orig_balance:,.2f}** | Receiver: **${st.session_state.dest_balance:,.2f}**")

# 3. User Input
st.markdown("### Initiate Transaction")
col1, col2, col3 = st.columns(3)

with col1:
    trans_type = st.selectbox("Type", ['TRANSFER', 'CASH_OUT', 'PAYMENT', 'CASH_IN', 'DEBIT'])
with col2:
    amount = st.number_input("Amount ($)", min_value=1.0, value=500.0, step=100.0)
with col3:
    hour = st.slider("Time of Day", 0, 23, 14)

st.markdown("---")
# The "Hacker" Toggle
simulate_attack = st.toggle("🚨 Simulate Attack (Freeze Destination Ledger)")

# 4. Processing Engine
if st.button("Submit Transaction"):
    
    old_orig = st.session_state.orig_balance
    old_dest = st.session_state.dest_balance
    
    # --- BUSINESS RULES LAYER ---
    # Check for Insufficient Funds before running the ML model
    is_debit = trans_type in ['TRANSFER', 'CASH_OUT', 'PAYMENT', 'DEBIT']
    
    if is_debit and amount > old_orig:
        st.warning("⚠️ **INSUFFICIENT FUNDS:** Transaction declined. Sender balance cannot go below zero.")
        
    else:
        # --- MACHINE LEARNING LAYER ---
        # Standard perfect accounting
        if is_debit:
            new_orig = old_orig - amount
            new_dest = old_dest + amount
        else: # CASH_IN
            new_orig = old_orig + amount
            new_dest = old_dest - amount
            
        # The true PaySim Fraud Signature
        if simulate_attack:
            new_dest = old_dest 
            
        # Calculate features for the model
        error_orig = new_orig + amount - old_orig
        error_dest = old_dest + amount - new_dest
        
        input_data = {
            'amount': amount,
            'oldbalanceOrg': old_orig,
            'newbalanceOrig': new_orig,
            'oldbalanceDest': old_dest,
            'newbalanceDest': new_dest,
            'errorBalanceOrig': error_orig,
            'errorBalanceDest': error_dest,
            'HourOfDay': hour,
            'type_CASH_IN': 0, 'type_CASH_OUT': 0, 'type_DEBIT': 0, 'type_PAYMENT': 0, 'type_TRANSFER': 0
        }
        
        # Flip the chosen transaction type to 1
        input_data[f"type_{trans_type}"] = 1
        input_df = pd.DataFrame([input_data])
        
        # Make Prediction
        prediction = model.predict(input_df)[0]
        
        # Display Result
        if prediction == 1:
            st.error("🚨 **TRANSACTION BLOCKED:** High risk of fraud detected. Account frozen.")
        else:
            st.success("✅ **TRANSACTION APPROVED:** Ledger math aligns. Funds transferred.")
            
            # Update memory only if approved
            st.session_state.orig_balance = new_orig
            st.session_state.dest_balance = new_dest
            
            # Update the top banner dynamically!
            balance_banner.info(f"🏦 **Live Account Balances** | Sender: **${st.session_state.orig_balance:,.2f}** | Receiver: **${st.session_state.dest_balance:,.2f}**")