"""
Real-Time Payment Threat Analyzer - Streamlit Version
A simple web-based fraud detection system using Streamlit
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import time

# Page configuration
st.set_page_config(
    page_title="Payment Threat Analyzer",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1e40af;
        text-align: center;
        padding: 1rem;
        background: linear-gradient(90deg, #3b82f6 0%, #1e40af 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f8fafc;
        padding: 1rem;
        border-radius: 8px;
        border: 1px solid #e2e8f0;
    }
    .high-risk {
        background-color: #fee2e2;
        color: #991b1b;
        padding: 0.5rem;
        border-radius: 5px;
        font-weight: bold;
    }
    .medium-risk {
        background-color: #fef3c7;
        color: #92400e;
        padding: 0.5rem;
        border-radius: 5px;
        font-weight: bold;
    }
    .low-risk {
        background-color: #d1fae5;
        color: #065f46;
        padding: 0.5rem;
        border-radius: 5px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)


class FraudDetectionModel:
    """ML Model for fraud detection"""
    
    def __init__(self):
        self.weights = {
            'amount': 0.30,
            'velocity': 0.25,
            'location': 0.20,
            'time': 0.15,
            'device': 0.10
        }
        self.high_risk_countries = ['XX', 'YY', 'ZZ']
    
    def assess_amount_risk(self, amount):
        if amount > 10000:
            return 0.9
        elif amount > 5000:
            return 0.7
        elif amount > 1000:
            return 0.4
        return 0.1
    
    def assess_velocity_risk(self, velocity):
        if velocity > 10:
            return 0.95
        elif velocity > 5:
            return 0.7
        elif velocity > 3:
            return 0.4
        return 0.1
    
    def assess_location_risk(self, country, is_new):
        if country in self.high_risk_countries:
            return 0.8
        elif is_new:
            return 0.5
        return 0.1
    
    def assess_time_risk(self, hour):
        if 2 <= hour <= 5:
            return 0.6
        return 0.1
    
    def assess_device_risk(self, is_new_device):
        return 0.7 if is_new_device else 0.1
    
    def calculate_risk_score(self, transaction):
        amount_risk = self.assess_amount_risk(transaction['amount'])
        velocity_risk = self.assess_velocity_risk(transaction['velocity'])
        location_risk = self.assess_location_risk(
            transaction['country'], 
            transaction['new_location']
        )
        time_risk = self.assess_time_risk(transaction['hour'])
        device_risk = self.assess_device_risk(transaction['new_device'])
        
        score = (
            amount_risk * self.weights['amount'] +
            velocity_risk * self.weights['velocity'] +
            location_risk * self.weights['location'] +
            time_risk * self.weights['time'] +
            device_risk * self.weights['device']
        ) * 100
        
        return min(100, max(0, score))
    
    def classify(self, risk_score):
        if risk_score >= 70:
            return 'HIGH', 'BLOCK', '🚫'
        elif risk_score >= 40:
            return 'MEDIUM', 'REVIEW', '⚠️'
        return 'LOW', 'APPROVE', '✅'


def generate_transaction(txn_id):
    """Generate sample transaction"""
    amounts = [50, 150, 500, 1200, 3500, 7500, 12000]
    countries = ['US', 'UK', 'CA', 'DE', 'FR', 'IN', 'AU', 'XX']
    
    return {
        'id': f'TXN{str(txn_id).zfill(6)}',
        'amount': random.choice(amounts),
        'velocity': random.randint(1, 12),
        'country': random.choice(countries),
        'new_location': random.random() > 0.7,
        'hour': random.randint(0, 23),
        'new_device': random.random() > 0.7,
        'customer': f'CUST{random.randint(1000, 9999)}',
        'merchant': f'Merchant {random.randint(1, 100)}',
        'timestamp': datetime.now().strftime('%H:%M:%S')
    }


# Initialize session state
if 'transactions' not in st.session_state:
    st.session_state.transactions = []
    st.session_state.stats = {
        'total': 0,
        'blocked': 0,
        'approved': 0,
        'review': 0
    }
    st.session_state.is_monitoring = False
    st.session_state.model = FraudDetectionModel()
    st.session_state.transaction_counter = 1

# Header
st.markdown('<div class="main-header">🛡️ Real-Time Payment Threat Analyzer</div>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; color: #64748b; margin-bottom: 2rem;">AI/ML Powered Fraud Detection System</p>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Controls")
    
    if st.button("▶️ Start Monitoring" if not st.session_state.is_monitoring else "⏸️ Stop Monitoring", 
                 use_container_width=True):
        st.session_state.is_monitoring = not st.session_state.is_monitoring
    
    st.divider()
    
    st.header("📊 Model Configuration")
    st.write("**Feature Weights:**")
    st.progress(30, text="Amount Risk: 30%")
    st.progress(25, text="Velocity Risk: 25%")
    st.progress(20, text="Location Risk: 20%")
    st.progress(15, text="Time Risk: 15%")
    st.progress(10, text="Device Risk: 10%")
    
    st.divider()
    
    st.header("🎯 Thresholds")
    st.metric("High Risk", "≥ 70%", delta="Block", delta_color="inverse")
    st.metric("Medium Risk", "40-69%", delta="Review", delta_color="off")
    st.metric("Low Risk", "< 40%", delta="Approve", delta_color="normal")

# Main content
# Statistics Cards
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        label="📊 Total Transactions",
        value=st.session_state.stats['total'],
        delta="+1" if st.session_state.stats['total'] > 0 else None
    )

with col2:
    st.metric(
        label="🚫 Blocked",
        value=st.session_state.stats['blocked'],
        delta=f"{(st.session_state.stats['blocked']/max(1, st.session_state.stats['total'])*100):.1f}%"
    )

with col3:
    st.metric(
        label="⚠️ Under Review",
        value=st.session_state.stats['review'],
        delta=f"{(st.session_state.stats['review']/max(1, st.session_state.stats['total'])*100):.1f}%"
    )

with col4:
    st.metric(
        label="✅ Approved",
        value=st.session_state.stats['approved'],
        delta=f"{(st.session_state.stats['approved']/max(1, st.session_state.stats['total'])*100):.1f}%"
    )

with col5:
    total_amount = sum([t['amount'] for t in st.session_state.transactions])
    st.metric(
        label="💰 Total Amount",
        value=f"${total_amount:,.0f}",
        delta="USD"
    )

st.divider()

# Live Monitoring Section
st.header("📡 Live Transaction Monitoring")

# Auto-refresh when monitoring
if st.session_state.is_monitoring:
    # Generate new transaction
    txn = generate_transaction(st.session_state.transaction_counter)
    risk_score = st.session_state.model.calculate_risk_score(txn)
    threat_level, action, icon = st.session_state.model.classify(risk_score)
    
    # Create transaction record
    txn_record = {
        'ID': txn['id'],
        'Amount': f"${txn['amount']:,}",
        'Customer': txn['customer'],
        'Country': txn['country'],
        'Risk Score': f"{risk_score:.1f}%",
        'Threat Level': threat_level,
        'Action': f"{icon} {action}",
        'Time': txn['timestamp'],
        'amount': txn['amount']  # for calculation
    }
    
    # Update stats
    st.session_state.stats['total'] += 1
    if action == 'BLOCK':
        st.session_state.stats['blocked'] += 1
    elif action == 'REVIEW':
        st.session_state.stats['review'] += 1
    else:
        st.session_state.stats['approved'] += 1
    
    # Add to transactions list (keep last 50)
    st.session_state.transactions.insert(0, txn_record)
    st.session_state.transactions = st.session_state.transactions[:50]
    st.session_state.transaction_counter += 1
    
    # Show alert for high risk
    if threat_level == 'HIGH':
        st.error(f"🚨 **HIGH RISK TRANSACTION BLOCKED!** Transaction {txn['id']} - Risk Score: {risk_score:.1f}%")
    
    time.sleep(2)
    st.rerun()

# Display transactions table
if len(st.session_state.transactions) > 0:
    # Create DataFrame
    df = pd.DataFrame(st.session_state.transactions)
    df_display = df.drop('amount', axis=1)
    
    # Color code based on threat level
    def highlight_risk(row):
        if 'HIGH' in str(row['Threat Level']):
            return ['background-color: #fee2e2'] * len(row)
        elif 'MEDIUM' in str(row['Threat Level']):
            return ['background-color: #fef3c7'] * len(row)
        else:
            return ['background-color: #d1fae5'] * len(row)
    
    st.dataframe(
        df_display.style.apply(highlight_risk, axis=1),
        use_container_width=True,
        hide_index=True,
        height=400
    )
    
    # Analytics Section
    st.divider()
    st.header("📈 Analytics Dashboard")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Risk Score Distribution")
        risk_scores = [float(t['Risk Score'].replace('%', '')) for t in st.session_state.transactions]
        
        chart_data = pd.DataFrame({
            'Risk Score': risk_scores,
            'Transaction': range(len(risk_scores))
        })
        st.line_chart(chart_data.set_index('Transaction'))
    
    with col2:
        st.subheader("Threat Level Breakdown")
        threat_counts = pd.DataFrame(st.session_state.transactions)['Threat Level'].value_counts()
        st.bar_chart(threat_counts)

else:
    st.info("👆 Click **Start Monitoring** to begin analyzing transactions in real-time!")
    st.markdown("""
    ### 🚀 How it works:
    
    1. **Start Monitoring** - Begin real-time transaction analysis
    2. **AI Analysis** - Each transaction is analyzed using 5 key factors
    3. **Automated Action** - System automatically approves, reviews, or blocks
    4. **Live Dashboard** - Watch statistics update in real-time
    
    **Features Analyzed:**
    - 💰 Transaction Amount (30% weight)
    - 🚀 Transaction Velocity (25% weight)
    - 🌍 Geographic Location (20% weight)
    - ⏰ Time Patterns (15% weight)
    - 📱 Device Fingerprint (10% weight)
    """)

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: #94a3b8; padding: 1rem;'>
    <p>🛡️ <strong>Real-Time Payment Threat Analyzer</strong> | Powered by AI & ML</p>
    <p>Built with Streamlit • Python • Machine Learning</p>
</div>
""", unsafe_allow_html=True)
