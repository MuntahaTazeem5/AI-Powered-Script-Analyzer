import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from PIL import Image
import json

# Configure page
st.set_page_config(
    page_title="AI-Powered Receipt Analyzer",
    page_icon="🧾",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .insight-box {
        background-color: #e8f4fd;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def main():
    st.markdown('<h1 class="main-header">🧾 AI-Powered Receipt Analyzer</h1>', unsafe_allow_html=True)
    
    # Sidebar
    st.sidebar.header("Configuration")
    ocr_method = st.sidebar.selectbox("OCR Method", ["easyocr", "tesseract"])
    api_key = st.sidebar.text_input("Google API Key (Optional)", type="password")
    
    # File upload
    st.header("Upload Receipt")
    uploaded_file = st.file_uploader("Choose a receipt image...", type=['png', 'jpg', 'jpeg'])
    
    if uploaded_file is not None:
        # Display uploaded image
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.subheader("Original Receipt")
            image = Image.open(uploaded_file)
            st.image(image, use_column_width=True)
        
        # Analyze button
        if st.button("🔍 Analyze Receipt", type="primary"):
            with st.spinner("Analyzing receipt..."):
                # Simulate analysis with demo data
                results = get_demo_results()
                display_results(results)
    
    # Demo button
    if st.button("🎯 View Demo Analysis"):
        results = get_demo_results()
        display_results(results)

def get_demo_results():
    """Generate demo results for testing."""
    return {
        'receipt_info': {
            'merchant': 'SuperMart Grocery Store',
            'date': '2024-01-15',
            'total': 67.43,
            'item_count': 8
        },
        'items': [
            {'name': 'Organic Milk', 'price': 4.99, 'category': 'dairy', 'quantity': 1},
            {'name': 'Whole Wheat Bread', 'price': 3.49, 'category': 'bakery', 'quantity': 1},
            {'name': 'Chicken Breast', 'price': 12.99, 'category': 'meat', 'quantity': 1},
            {'name': 'Fresh Apples', 'price': 5.99, 'category': 'produce', 'quantity': 1},
            {'name': 'Greek Yogurt', 'price': 6.99, 'category': 'dairy', 'quantity': 2},
            {'name': 'Premium Coffee', 'price': 15.99, 'category': 'beverages', 'quantity': 1},
            {'name': 'Potato Chips', 'price': 3.99, 'category': 'snacks', 'quantity': 2},
            {'name': 'Ice Cream', 'price': 7.99, 'category': 'frozen', 'quantity': 1}
        ],
        'category_summary': {
            'categories': {
                'dairy': {'total': 11.98, 'percentage': 17.8, 'item_count': 2},
                'bakery': {'total': 3.49, 'percentage': 5.2, 'item_count': 1},
                'meat': {'total': 12.99, 'percentage': 19.3, 'item_count': 1},
                'produce': {'total': 5.99, 'percentage': 8.9, 'item_count': 1},
                'beverages': {'total': 15.99, 'percentage': 23.7, 'item_count': 1},
                'snacks': {'total': 3.99, 'percentage': 5.9, 'item_count': 1},
                'frozen': {'total': 7.99, 'percentage': 11.9, 'item_count': 1}
            },
            'total_spending': 67.43,
            'total_items': 8
        },
        'insights': [
            "Your highest spending category is Beverages at $15.99 (23.7% of total)",
            "Your spending is concentrated in few categories (60.8% in top 3 categories)",
            "⚠️ High spending in Beverages: 23.7% of total budget",
            "Consider reducing beverage expenses to save money"
        ],
        'llm_advice': """Based on your spending patterns, here are personalized recommendations:

1. **BUDGET RECOMMENDATIONS**: Consider allocating 20% for beverages, 15% for dairy, and 10% for snacks.

2. **MONEY-SAVING TIPS**: Buy beverages in bulk, look for dairy sales, and limit snack purchases.

3. **FINANCIAL HEALTH INSIGHTS**: Your spending shows good variety but beverages are high. Consider meal planning.

4. **ACTIONABLE NEXT STEPS**: Set monthly beverage budget, compare prices, and use coupons for dairy products.""",
        'anomalies': [
            {
                'type': 'expensive_item',
                'item': {'name': 'Premium Coffee', 'price': 15.99},
                'reason': 'Price ($15.99) is significantly above average ($8.43)'
            }
        ]
    }

def display_results(results):
    """Display analysis results."""
    st.markdown("---")
    st.header("📊 Analysis Results")
    
    # Key metrics
    receipt_info = results['receipt_info']
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Spending", f"${receipt_info.get('total', 0):.2f}")
    
    with col2:
        st.metric("Items Purchased", receipt_info.get('item_count', 0))
    
    with col3:
        st.metric("Categories", len(results['category_summary']['categories']))
    
    with col4:
        st.metric("Merchant", receipt_info.get('merchant', 'Unknown'))
    
    # Category breakdown
    st.subheader("📈 Spending by Category")
    
    categories_data = []
    for category, data in results['category_summary']['categories'].items():
        categories_data.append({
            'Category': category.replace('_', ' ').title(),
            'Amount': data['total'],
            'Percentage': data['percentage'],
            'Items': data['item_count']
        })
    
    df_categories = pd.DataFrame(categories_data)
    st.dataframe(df_categories, use_container_width=True)
    
    # Charts
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Spending Distribution")
        fig, ax = plt.subplots(figsize=(8, 6))
        colors = plt.cm.Set3(range(len(df_categories)))
        ax.pie(df_categories['Amount'], labels=df_categories['Category'], autopct='%1.1f%%', colors=colors)
        ax.set_title('Spending by Category')
        st.pyplot(fig)
    
    with col2:
        st.subheader("Category Comparison")
        fig, ax = plt.subplots(figsize=(8, 6))
        bars = ax.bar(df_categories['Category'], df_categories['Amount'], color=colors)
        ax.set_xlabel('Category')
        ax.set_ylabel('Amount ($)')
        ax.set_title('Spending by Category')
        plt.xticks(rotation=45, ha='right')
        
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'${height:.2f}', ha='center', va='bottom')
        
        st.pyplot(fig)
    
    # Items breakdown
    st.subheader("🛍️ Item Details")
    items_data = []
    for item in results['items']:
        items_data.append({
            'Item': item['name'],
            'Category': item['category'].replace('_', ' ').title(),
            'Price': f"${item['price']:.2f}",
            'Quantity': item['quantity']
        })
    
    df_items = pd.DataFrame(items_data)
    st.dataframe(df_items, use_container_width=True)
    
    # Insights
    if results['insights']:
        st.subheader("💡 Key Insights")
        for insight in results['insights']:
            st.markdown(f'<div class="insight-box">{insight}</div>', unsafe_allow_html=True)
    
    # Anomalies
    if results['anomalies']:
        st.subheader("⚠️ Spending Anomalies")
        for anomaly in results['anomalies']:
            item = anomaly['item']
            st.markdown(f"""
            <div class="insight-box">
                <strong>{anomaly['type'].replace('_', ' ').title()}:</strong> 
                {item['name']} - ${item['price']:.2f}<br>
                <em>Reason: {anomaly['reason']}</em>
            </div>
            """, unsafe_allow_html=True)
    
    # AI Financial Advice
    if results['llm_advice']:
        st.subheader("🤖 AI Financial Advice")
        st.markdown(f'<div class="insight-box">{results["llm_advice"]}</div>', unsafe_allow_html=True)
    
    # Download options
    st.subheader("📥 Export Results")
    col1, col2 = st.columns(2)
    
    with col1:
        if st.download_button(
            label="📄 Download Summary Report",
            data=json.dumps(results, indent=2),
            file_name="receipt_analysis.json",
            mime="application/json"
        ):
            st.success("Report downloaded!")

if __name__ == "__main__":
    main()
