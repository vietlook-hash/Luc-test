import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import sys
import os
sys.path.append('..')
from utils.data_fetcher import DataFetcher

# Initialize utilities  
data_fetcher = DataFetcher()

st.title("🔄 Business Automation Tracker")
st.markdown("Monitor Royal Legend JSC operations and GenAI automation workflows")

# Automation overview
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Active Workflows",
        value="12",
        delta="2 new this week"
    )

with col2:
    st.metric(
        label="Success Rate",
        value="94.7%",
        delta="1.2% improvement"
    )

with col3:
    st.metric(
        label="Time Saved",
        value="187 hrs",
        delta="23 hrs this week"
    )

with col4:
    st.metric(
        label="Cost Reduction",
        value="$15,240",
        delta="$1,890 this month"
    )

st.markdown("---")

# Workflow status dashboard
st.subheader("🔧 Automation Workflow Status")

# Generate workflow data
workflows = [
    {
        'Workflow': 'Lead Generation',
        'Status': 'Active',
        'Last Run': '2 hours ago',
        'Success Rate': '96%',
        'Leads Generated': 147,
        'Department': 'Sales'
    },
    {
        'Workflow': 'Customer Onboarding',
        'Status': 'Active',
        'Last Run': '15 minutes ago',
        'Success Rate': '98%',
        'Customers Processed': 23,
        'Department': 'Operations'
    },
    {
        'Workflow': 'Invoice Processing',
        'Status': 'Active',
        'Last Run': '1 hour ago',
        'Success Rate': '92%',
        'Invoices Processed': 89,
        'Department': 'Finance'
    },
    {
        'Workflow': 'Quality Control Reports',
        'Status': 'Warning',
        'Last Run': '4 hours ago',
        'Success Rate': '87%',
        'Reports Generated': 34,
        'Department': 'Quality'
    },
    {
        'Workflow': 'Inventory Management',
        'Status': 'Active',
        'Last Run': '30 minutes ago',
        'Success Rate': '95%',
        'Items Updated': 1247,
        'Department': 'Operations'
    },
    {
        'Workflow': 'Customer Support Routing',
        'Status': 'Error',
        'Last Run': '6 hours ago',
        'Success Rate': '78%',
        'Tickets Routed': 56,
        'Department': 'Support'
    }
]

workflow_df = pd.DataFrame(workflows)

# Color code based on status
def get_status_color(status):
    if status == 'Active':
        return '🟢'
    elif status == 'Warning':
        return '🟡'
    else:
        return '🔴'

workflow_df['Status'] = workflow_df['Status'].apply(lambda x: f"{get_status_color(x)} {x}")

st.dataframe(workflow_df, use_container_width=True)

# Charts section
col1, col2 = st.columns(2)

with col1:
    st.subheader("Workflow Performance Trends")
    
    # Generate time series data for workflow performance
    dates = pd.date_range(start='2024-01-01', periods=30, freq='D')
    performance_data = {
        'Date': dates,
        'Success Rate': np.random.normal(94, 2, 30),
        'Workflows Executed': np.random.poisson(150, 30),
        'Errors': np.random.poisson(8, 30)
    }
    
    perf_df = pd.DataFrame(performance_data)
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=perf_df['Date'],
        y=perf_df['Success Rate'],
        mode='lines+markers',
        name='Success Rate (%)',
        line=dict(color='#00ff88')
    ))
    
    fig.update_layout(
        title="30-Day Success Rate Trend",
        xaxis_title="Date",
        yaxis_title="Success Rate (%)",
        height=300
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Department Automation Distribution")
    
    dept_data = workflow_df.groupby('Department').size().to_frame('Workflows').reset_index()
    
    fig = px.pie(
        dept_data,
        values='Workflows',
        names='Department',
        title="Workflows by Department"
    )
    fig.update_layout(height=300)
    st.plotly_chart(fig, use_container_width=True)

# Detailed workflow analysis
st.markdown("---")

tab1, tab2, tab3 = st.tabs(["Sales Automation", "Operations", "GenAI Insights"])

with tab1:
    st.subheader("Sales & Customer Management Automation")
    
    # Sales metrics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Leads Generated (MTD)", "2,847", "+23%")
        st.metric("Conversion Rate", "12.4%", "+1.8%")
    
    with col2:
        st.metric("Avg Response Time", "4.2 min", "-1.3 min")
        st.metric("Customer Satisfaction", "4.6/5", "+0.2")
    
    with col3:
        st.metric("Sales Pipeline Value", "$487K", "+$67K")
        st.metric("Automated Follow-ups", "1,234", "+45%")
    
    # Sales automation workflow details
    st.subheader("Active Sales Workflows")
    
    sales_workflows = [
        {
            'Process': 'Email Campaign Automation',
            'Trigger': 'New Lead Entry',
            'Actions': 'Send welcome email, schedule follow-up, update CRM',
            'Frequency': 'Real-time',
            'Last Success': '5 minutes ago'
        },
        {
            'Process': 'Lead Scoring',
            'Trigger': 'Customer Interaction',
            'Actions': 'Analyze behavior, update score, notify sales team',
            'Frequency': 'Hourly',
            'Last Success': '23 minutes ago'
        },
        {
            'Process': 'Quote Generation',
            'Trigger': 'Quote Request',
            'Actions': 'Calculate pricing, generate PDF, send to customer',
            'Frequency': 'On-demand',
            'Last Success': '1 hour ago'
        }
    ]
    
    sales_df = pd.DataFrame(sales_workflows)
    st.dataframe(sales_df, use_container_width=True)

with tab2:
    st.subheader("Cashew Export Operations")
    
    # Operations metrics
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Orders Processed", "1,456", "+12%")
        st.metric("Quality Score", "98.2%", "+0.5%")
        st.metric("On-time Delivery", "96.7%", "+2.1%")
    
    with col2:
        st.metric("Inventory Turnover", "8.4x", "+0.7x")
        st.metric("Cost per Order", "$23.45", "-$1.20")
        st.metric("Error Rate", "0.8%", "-0.3%")
    
    # Process automation status
    st.subheader("Operational Process Status")
    
    operations = [
        {'Process': 'Order Processing', 'Status': 'Automated', 'Efficiency': '94%', 'Daily Volume': 145},
        {'Process': 'Quality Inspection', 'Status': 'Semi-Automated', 'Efficiency': '87%', 'Daily Volume': 89},
        {'Process': 'Inventory Updates', 'Status': 'Automated', 'Efficiency': '99%', 'Daily Volume': 1247},
        {'Process': 'Shipping Labels', 'Status': 'Automated', 'Efficiency': '96%', 'Daily Volume': 134},
        {'Process': 'Customer Notifications', 'Status': 'Automated', 'Efficiency': '98%', 'Daily Volume': 267}
    ]
    
    ops_df = pd.DataFrame(operations)
    
    fig = px.bar(
        ops_df,
        x='Process',
        y='Daily Volume',
        color='Efficiency',
        title="Daily Process Volume by Efficiency",
        color_continuous_scale='Viridis'
    )
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    st.subheader("GenAI Automation Insights")
    
    # GenAI performance metrics
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("AI Model Accuracy", "91.3%", "+2.1%")
        st.metric("Processing Speed", "2.1s avg", "-0.4s")
        st.metric("Cost per Operation", "$0.03", "-$0.01")
    
    with col2:
        st.metric("Models Deployed", "8", "+2")
        st.metric("API Calls (Daily)", "15,247", "+1,234")
        st.metric("Uptime", "99.7%", "+0.2%")
    
    # AI model performance
    st.subheader("AI Model Performance Dashboard")
    
    ai_models = [
        {
            'Model': 'Document Classification',
            'Type': 'NLP',
            'Accuracy': '94.2%',
            'Daily Usage': '3,247',
            'Last Updated': '2 days ago',
            'Status': 'Production'
        },
        {
            'Model': 'Quality Prediction',
            'Type': 'Computer Vision',
            'Accuracy': '96.8%',
            'Daily Usage': '1,456',
            'Last Updated': '1 week ago',
            'Status': 'Production'
        },
        {
            'Model': 'Demand Forecasting',
            'Type': 'Time Series',
            'Accuracy': '87.3%',
            'Daily Usage': '245',
            'Last Updated': '3 days ago',
            'Status': 'Production'
        },
        {
            'Model': 'Price Optimization',
            'Type': 'Regression',
            'Accuracy': '89.7%',
            'Daily Usage': '567',
            'Last Updated': '5 days ago',
            'Status': 'Testing'
        }
    ]
    
    ai_df = pd.DataFrame(ai_models)
    st.dataframe(ai_df, use_container_width=True)
    
    # ROI Analysis
    st.subheader("Automation ROI Analysis")
    
    roi_data = {
        'Category': ['Labor Cost Savings', 'Error Reduction', 'Time Savings', 'Productivity Gains'],
        'Monthly Savings ($)': [12450, 3670, 8920, 15240],
        'Implementation Cost ($)': [5000, 2000, 3500, 8000]
    }
    
    roi_df = pd.DataFrame(roi_data)
    roi_df['ROI (%)'] = ((roi_df['Monthly Savings ($)'] * 12 - roi_df['Implementation Cost ($)']) / roi_df['Implementation Cost ($)']) * 100
    
    fig = px.bar(
        roi_df,
        x='Category',
        y=['Monthly Savings ($)', 'Implementation Cost ($)'],
        title="Cost-Benefit Analysis of Automation",
        barmode='group'
    )
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)
    
    # ROI summary
    total_monthly_savings = roi_df['Monthly Savings ($)'].sum()
    total_implementation = roi_df['Implementation Cost ($)'].sum()
    overall_roi = ((total_monthly_savings * 12 - total_implementation) / total_implementation) * 100
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Monthly Savings", f"${total_monthly_savings:,}")
    
    with col2:
        st.metric("Annual ROI", f"{overall_roi:.1f}%")
    
    with col3:
        st.metric("Payback Period", f"{total_implementation / total_monthly_savings:.1f} months")

# Alerts and recommendations
st.markdown("---")
st.subheader("🚨 Automation Alerts & Recommendations")

alerts = [
    {
        'type': 'warning',
        'message': 'Customer Support Routing workflow has 78% success rate - requires attention'
    },
    {
        'type': 'info',
        'message': 'Quality Control workflow can be optimized - consider upgrading AI model'
    },
    {
        'type': 'success',
        'message': 'Lead Generation automation exceeded target by 23% this month'
    }
]

for alert in alerts:
    if alert['type'] == 'warning':
        st.warning(f"⚠️ {alert['message']}")
    elif alert['type'] == 'success':
        st.success(f"✅ {alert['message']}")
    else:
        st.info(f"ℹ️ {alert['message']}")
