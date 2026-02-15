import streamlit as st
import os
import sys
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from PIL import Image
import json
from io import BytesIO

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.receipt_analyzer import ReceiptAnalyzer

# Configure page
st.set_page_config(
    page_title="AI-Powered Receipt Analyzer",
    page_icon="🧾",
    layout="wide",
    initial_sidebar_state="expanded"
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
    
    # Sidebar for configuration
    st.sidebar.header("Configuration")
    
    # OCR Method Selection
    ocr_method = st.sidebar.selectbox(
        "Select OCR Method",
        ["easyocr", "tesseract"],
        help="EasyOCR generally provides better accuracy for receipts"
    )
    
    # API Key input
    api_key = st.sidebar.text_input(
        "Google API Key (for AI Advice)",
        type="password",
        help="Enter your Google Gemini API key to get AI-powered financial advice"
    )
    
    # File upload
    st.header("Upload Receipt")
    uploaded_file = st.file_uploader(
        "Choose a receipt image...",
        type=['png', 'jpg', 'jpeg', 'tiff', 'bmp']
    )
    
    if uploaded_file is not None:
        # Display uploaded image
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.subheader("Original Receipt")
            image = Image.open(uploaded_file)
            st.image(image, use_column_width=True)
        
        # Analyze button
        if st.button("🔍 Analyze Receipt", type="primary"):
            with st.spinner("Analyzing receipt... This may take a moment."):
                try:
                    # Save uploaded file temporarily
                    temp_path = "temp_receipt.jpg"
                    image.save(temp_path)
                    
                    # Initialize analyzer
                    analyzer = ReceiptAnalyzer(ocr_method=ocr_method, api_key=api_key if api_key else None)
                    
                    # Analyze receipt
                    results = analyzer.analyze_receipt(temp_path, save_processed=False)
                    
                    # Clean up temp file
                    if os.path.exists(temp_path):
                        os.remove(temp_path)
                    
                    # Display results
                    display_results(results, analyzer)
                    
                except Exception as e:
                    st.error(f"Error analyzing receipt: {str(e)}")
    
    # Instructions
    st.sidebar.markdown("---")
    st.sidebar.header("Instructions")
    st.sidebar.markdown("""
    1. **Upload a receipt image** (PNG, JPG, etc.)
    2. **Choose OCR method** (EasyOCR recommended)
    3. **Optional**: Add Google API key for AI advice
    4. **Click "Analyze Receipt"**
    5. **Review the analysis results**
    
    **Features:**
    - 🖼️ Image preprocessing
    - 📝 OCR text extraction
    - 📊 Automatic categorization
    - 💰 Spending analysis
    - 🤖 AI financial advice
    """)

def display_results(results, analyzer):
    """Display analysis results in a structured format."""
    
    if 'error' in results:
        st.error(f"Analysis failed: {results['error']}")
        return
    
    # Main results container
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
    
    # Create DataFrame for categories
    categories_data = []
    for category, data in results['category_summary']['categories'].items():
        categories_data.append({
            'Category': category.replace('_', ' ').title(),
            'Amount': data['total'],
            'Percentage': data['percentage'],
            'Items': data['item_count']
        })
    
    df_categories = pd.DataFrame(categories_data)
    
    # Display category table
    st.dataframe(df_categories, use_container_width=True)
    
    # Pie chart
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
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'${height:.2f}', ha='center', va='bottom')
        
        st.pyplot(fig)
    
    # Items breakdown
    if results['items']:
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
    
    # Download results
    st.subheader("📥 Export Results")
    
    # Generate summary report
    summary_report = analyzer.get_summary_report(results)
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.download_button(
            label="📄 Download Summary Report",
            data=summary_report,
            file_name="receipt_analysis_report.txt",
            mime="text/plain"
        ):
            st.success("Report downloaded!")
    
    with col2:
        if st.download_button(
            label="📊 Download JSON Data",
            data=json.dumps(results, indent=2),
            file_name="receipt_analysis_data.json",
            mime="application/json"
        ):
            st.success("Data downloaded!")

if __name__ == "__main__":
    main()
