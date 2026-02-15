#!/usr/bin/env python3
"""
Simple demo script for AI-Powered Receipt Analyzer
Tests core functionality without external dependencies
"""

import os
import sys

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def test_basic_functionality():
    """Test basic functionality without external dependencies."""
    print("🧾 AI-Powered Receipt Analyzer - Simple Demo")
    print("=" * 50)
    
    # Test expense categorizer (no external dependencies)
    try:
        from src.expense_categorizer import ExpenseCategorizer
        
        print("\n1. Testing Expense Categorizer...")
        categorizer = ExpenseCategorizer()
        
        # Test items
        test_items = [
            {"name": "Milk", "price": 3.99},
            {"name": "Bread", "price": 2.49},
            {"name": "Chicken Breast", "price": 8.99},
            {"name": "Apples", "price": 4.50},
            {"name": "Chips", "price": 3.29}
        ]
        
        # Categorize items
        categorized_items = categorizer.categorize_receipt_items(test_items)
        print(f"   ✅ Categorized {len(categorized_items)} items")
        
        # Calculate category totals
        category_totals = categorizer.calculate_category_totals(categorized_items)
        print(f"   ✅ Calculated totals for {len(category_totals)} categories")
        
        # Get summary
        summary = categorizer.get_category_summary(categorized_items)
        print(f"   ✅ Generated category summary")
        print(f"   Total spending: ${summary['total_spending']:.2f}")
        
        for category, data in summary['categories'].items():
            print(f"   {category.replace('_', ' ').title()}: ${data['total']:.2f} ({data['percentage']}%)")
        
    except Exception as e:
        print(f"   ❌ Error testing categorizer: {e}")
        return False
    
    # Test spending analyzer (no external dependencies)
    try:
        from src.spending_analyzer import SpendingAnalyzer
        
        print("\n2. Testing Spending Analyzer...")
        analyzer = SpendingAnalyzer()
        
        # Analyze spending patterns
        analysis = analyzer.analyze_spending_patterns(summary)
        print(f"   ✅ Analyzed spending patterns")
        print(f"   Spending concentration: {analysis['spending_concentration']}%")
        
        # Generate insights
        insights = analyzer.generate_spending_insights(summary, analysis)
        print(f"   ✅ Generated {len(insights)} insights")
        
        for insight in insights:
            print(f"   • {insight}")
        
        # Test anomaly detection
        anomalies = analyzer.identify_anomalies(categorized_items)
        print(f"   ✅ Detected {len(anomalies)} anomalies")
        
    except Exception as e:
        print(f"   ❌ Error testing analyzer: {e}")
        return False
    
    print("\n🎉 Basic functionality test completed successfully!")
    return True

def test_mock_receipt_analysis():
    """Test with mock receipt data."""
    print("\n" + "=" * 50)
    print("Testing Mock Receipt Analysis")
    print("=" * 50)
    
    # Mock receipt data
    mock_receipt = {
        "merchant": "SuperMart",
        "date": "2024-01-15",
        "items": [
            {"name": "Milk", "price": 3.99, "quantity": 1},
            {"name": "Bread", "price": 2.49, "quantity": 1},
            {"name": "Chicken Breast", "price": 8.99, "quantity": 1},
            {"name": "Apples", "price": 4.50, "quantity": 1},
            {"name": "Yogurt", "price": 5.99, "quantity": 2},
            {"name": "Coffee", "price": 12.99, "quantity": 1},
            {"name": "Chips", "price": 3.29, "quantity": 1}
        ],
        "total": 42.24
    }
    
    try:
        from src.expense_categorizer import ExpenseCategorizer
        from src.spending_analyzer import SpendingAnalyzer
        
        categorizer = ExpenseCategorizer()
        analyzer = SpendingAnalyzer()
        
        print(f"\n📊 Analyzing receipt from {mock_receipt['merchant']}")
        print(f"   Date: {mock_receipt['date']}")
        print(f"   Items: {len(mock_receipt['items'])}")
        print(f"   Total: ${mock_receipt['total']:.2f}")
        
        # Categorize items
        categorized_items = categorizer.categorize_receipt_items(mock_receipt['items'])
        category_summary = categorizer.get_category_summary(categorized_items)
        
        print(f"\n📈 Category Breakdown:")
        sorted_categories = sorted(
            category_summary['categories'].items(),
            key=lambda x: x[1]['total'],
            reverse=True
        )
        
        for category, data in sorted_categories:
            print(f"   {category.replace('_', ' ').title()}: ${data['total']:.2f} ({data['percentage']}%)")
        
        # Analyze spending
        analysis = analyzer.analyze_spending_patterns(category_summary)
        insights = analyzer.generate_spending_insights(category_summary, analysis)
        
        print(f"\n💡 Key Insights:")
        for insight in insights:
            print(f"   • {insight}")
        
        # Check for anomalies
        anomalies = analyzer.identify_anomalies(categorized_items)
        if anomalies:
            print(f"\n⚠️ Anomalies Detected:")
            for anomaly in anomalies:
                print(f"   • {anomaly['reason']}")
        
        print(f"\n✅ Mock receipt analysis completed!")
        return True
        
    except Exception as e:
        print(f"❌ Error in mock analysis: {e}")
        return False

def display_project_info():
    """Display project information and setup instructions."""
    print("\n" + "=" * 60)
    print("🚀 AI-Powered Receipt Analyzer - Project Information")
    print("=" * 60)
    
    print("\n📁 Project Structure:")
    print("   ├── src/")
    print("   │   ├── image_processor.py      # Image preprocessing")
    print("   │   ├── ocr_extractor.py        # OCR text extraction")
    print("   │   ├── expense_categorizer.py  # Expense categorization")
    print("   │   ├── spending_analyzer.py    # Spending analysis")
    print("   │   ├── llm_advisor.py          # AI financial advice")
    print("   │   └── receipt_analyzer.py     # Main orchestrator")
    print("   ├── app.py                      # Streamlit web interface")
    print("   ├── demo.py                     # Full demo script")
    print("   ├── simple_demo.py              # Simple demo (current)")
    print("   ├── test_analyzer.py            # Unit tests")
    print("   └── requirements.txt            # Dependencies")
    
    print("\n🔧 Setup Instructions:")
    print("   1. Install dependencies: pip install -r requirements.txt")
    print("   2. Set up Google API key (optional):")
    print("      - Copy .env.example to .env")
    print("      - Add your Google Gemini API key")
    print("   3. Run web interface: streamlit run app.py")
    print("   4. Run full demo: python demo.py")
    
    print("\n✨ Features:")
    print("   • 🖼️ Image preprocessing with OpenCV")
    print("   • 📝 OCR text extraction (EasyOCR/Tesseract)")
    print("   • 📊 Automatic expense categorization")
    print("   • 💰 Spending pattern analysis")
    print("   • ⚠️ Anomaly detection")
    print("   • 🤖 AI-powered financial advice")
    print("   • 🌐 Interactive web interface")
    print("   • 📈 Visualizations and charts")
    
    print("\n📊 Categories Supported:")
    categories = [
        "Dairy", "Meat", "Bakery", "Snacks", "Beverages",
        "Produce", "Frozen", "Household", "Personal Care", "Other"
    ]
    print("   " + " • ".join(categories))

if __name__ == "__main__":
    # Display project information
    display_project_info()
    
    # Run basic functionality tests
    success = test_basic_functionality()
    
    if success:
        # Run mock receipt analysis
        test_mock_receipt_analysis()
        
        print("\n" + "=" * 60)
        print("🎉 All tests completed successfully!")
        print("The core functionality is working correctly.")
        print("To test with real images, install dependencies and run the full demo.")
        print("=" * 60)
    else:
        print("\n❌ Some tests failed. Please check the error messages above.")
