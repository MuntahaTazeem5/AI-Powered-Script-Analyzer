#!/usr/bin/env python3
"""
Demo script for AI-Powered Receipt Analyzer
Demonstrates the complete workflow with sample receipts
"""

import os
import sys
import json
from pathlib import Path

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.receipt_analyzer import ReceiptAnalyzer

def main():
    print("🧾 AI-Powered Receipt Analyzer - Demo")
    print("=" * 50)
    
    # Check for sample images
    sample_dir = Path("sample_receipts")
    if not sample_dir.exists():
        print("Creating sample_receipts directory...")
        sample_dir.mkdir()
        print("Please add receipt images to the 'sample_receipts' directory")
        print("Supported formats: PNG, JPG, JPEG, TIFF, BMP")
        return
    
    # Get sample images
    image_files = list(sample_dir.glob("*.jpg")) + list(sample_dir.glob("*.png")) + \
                  list(sample_dir.glob("*.jpeg")) + list(sample_dir.glob("*.tiff")) + \
                  list(sample_dir.glob("*.bmp"))
    
    if not image_files:
        print("No receipt images found in 'sample_receipts' directory")
        print("Please add some receipt images to test the analyzer")
        return
    
    print(f"Found {len(image_files)} receipt image(s)")
    
    # Get configuration
    print("\nConfiguration:")
    ocr_method = input("Select OCR method (easyocr/tesseract) [default: easyocr]: ").strip() or "easyocr"
    api_key = input("Enter Google API key for AI advice (optional): ").strip() or None
    
    # Initialize analyzer
    print(f"\nInitializing analyzer with {ocr_method}...")
    try:
        analyzer = ReceiptAnalyzer(ocr_method=ocr_method, api_key=api_key)
    except Exception as e:
        print(f"Error initializing analyzer: {e}")
        return
    
    # Analyze each receipt
    results_dir = Path("analysis_results")
    results_dir.mkdir(exist_ok=True)
    
    for i, image_path in enumerate(image_files, 1):
        print(f"\n{'='*50}")
        print(f"Analyzing receipt {i}/{len(image_files)}: {image_path.name}")
        print(f"{'='*50}")
        
        try:
            # Analyze receipt
            results = analyzer.analyze_receipt(str(image_path), save_processed=True)
            
            # Display summary
            print("\n📊 Quick Summary:")
            receipt_info = results['receipt_info']
            print(f"  Merchant: {receipt_info.get('merchant', 'Unknown')}")
            print(f"  Date: {receipt_info.get('date', 'Unknown')}")
            print(f"  Total: ${receipt_info.get('total', 0):.2f}")
            print(f"  Items: {receipt_info.get('item_count', 0)}")
            
            # Display top categories
            if results['category_summary']['categories']:
                print("\n📈 Top Spending Categories:")
                sorted_categories = sorted(
                    results['category_summary']['categories'].items(),
                    key=lambda x: x[1]['total'],
                    reverse=True
                )
                for category, data in sorted_categories[:3]:
                    print(f"  {category.replace('_', ' ').title()}: ${data['total']:.2f} ({data['percentage']}%)")
            
            # Display insights
            if results['insights']:
                print("\n💡 Key Insights:")
                for insight in results['insights'][:3]:
                    print(f"  • {insight}")
            
            # Display AI advice
            if results['llm_advice']:
                print("\n🤖 AI Financial Advice:")
                print(f"  {results['llm_advice'][:200]}...")
            
            # Save results
            output_file = results_dir / f"{image_path.stem}_analysis.json"
            analyzer.save_analysis_results(results, str(output_file))
            
            # Save summary report
            report_file = results_dir / f"{image_path.stem}_report.txt"
            summary_report = analyzer.get_summary_report(results)
            with open(report_file, 'w', encoding='utf-8') as f:
                f.write(summary_report)
            
            print(f"\n✅ Analysis complete!")
            print(f"   Results saved to: {output_file}")
            print(f"   Report saved to: {report_file}")
            
        except Exception as e:
            print(f"❌ Error analyzing {image_path.name}: {e}")
            continue
    
    print(f"\n{'='*50}")
    print("🎉 Demo completed!")
    print(f"Results saved in: {results_dir}")
    print(f"{'='*50}")

def create_sample_data():
    """Create sample receipt data for testing without images."""
    print("Creating sample receipt data for testing...")
    
    # Sample receipt data
    sample_receipts = [
        {
            "merchant": "SuperMart",
            "date": "2024-01-15",
            "items": [
                {"name": "Milk", "price": 3.99, "quantity": 1},
                {"name": "Bread", "price": 2.49, "quantity": 1},
                {"name": "Chicken Breast", "price": 8.99, "quantity": 1},
                {"name": "Apples", "price": 4.50, "quantity": 1},
                {"name": "Chips", "price": 3.29, "quantity": 1}
            ],
            "total": 23.26
        },
        {
            "merchant": "QuickStop",
            "date": "2024-01-16",
            "items": [
                {"name": "Coffee", "price": 4.99, "quantity": 1},
                {"name": "Donut", "price": 1.99, "quantity": 2},
                {"name": "Soda", "price": 2.49, "quantity": 1}
            ],
            "total": 11.46
        }
    ]
    
    # Test with sample data
    try:
        analyzer = ReceiptAnalyzer()
        
        for i, receipt_data in enumerate(sample_receipts, 1):
            print(f"\nTesting with sample receipt {i}...")
            
            # Categorize items
            categorized_items = analyzer.expense_categorizer.categorize_receipt_items(receipt_data['items'])
            category_summary = analyzer.expense_categorizer.get_category_summary(categorized_items)
            
            # Analyze spending
            analysis = analyzer.spending_analyzer.analyze_spending_patterns(category_summary)
            insights = analyzer.spending_analyzer.generate_spending_insights(category_summary, analysis)
            
            print(f"  Merchant: {receipt_data['merchant']}")
            print(f"  Total: ${receipt_data['total']:.2f}")
            print(f"  Categories: {len(category_summary['categories'])}")
            
            for category, data in category_summary['categories'].items():
                print(f"    {category}: ${data['total']:.2f} ({data['percentage']}%)")
            
            print(f"  Insights: {len(insights)}")
            for insight in insights:
                print(f"    • {insight}")
        
        print("\n✅ Sample data testing completed successfully!")
        
    except Exception as e:
        print(f"❌ Error testing sample data: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--sample":
        create_sample_data()
    else:
        main()
