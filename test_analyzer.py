#!/usr/bin/env python3
"""
Test script for AI-Powered Receipt Analyzer
Tests individual components and integration
"""

import os
import sys
import unittest
from unittest.mock import Mock, patch
from pathlib import Path

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.image_processor import ImageProcessor
from src.expense_categorizer import ExpenseCategorizer
from src.spending_analyzer import SpendingAnalyzer
from src.receipt_analyzer import ReceiptAnalyzer

class TestImageProcessor(unittest.TestCase):
    """Test image processing functionality."""
    
    def setUp(self):
        self.processor = ImageProcessor()
    
    def test_resize_image(self):
        """Test image resizing."""
        from PIL import Image
        
        # Create a test image
        test_image = Image.new('RGB', (2000, 1500), color='white')
        
        # Resize image
        resized = self.processor.resize_image(test_image, max_width=1000)
        
        # Check dimensions
        self.assertLessEqual(resized.width, 1000)
        self.assertEqual(resized.height, 750)  # Maintains aspect ratio

class TestExpenseCategorizer(unittest.TestCase):
    """Test expense categorization functionality."""
    
    def setUp(self):
        self.categorizer = ExpenseCategorizer()
    
    def test_categorize_single_item(self):
        """Test categorizing a single item."""
        # Test dairy item
        category = self.categorizer.categorize_item("Milk")
        self.assertEqual(category, "dairy")
        
        # Test meat item
        category = self.categorizer.categorize_item("Chicken Breast")
        self.assertEqual(category, "meat")
        
        # Test unknown item
        category = self.categorizer.categorize_item("Unknown Item")
        self.assertEqual(category, "other")
    
    def test_categorize_receipt_items(self):
        """Test categorizing multiple items."""
        items = [
            {"name": "Milk", "price": 3.99},
            {"name": "Bread", "price": 2.49},
            {"name": "Chicken", "price": 8.99}
        ]
        
        categorized = self.categorizer.categorize_receipt_items(items)
        
        self.assertEqual(len(categorized), 3)
        self.assertEqual(categorized[0]["category"], "dairy")
        self.assertEqual(categorized[1]["category"], "bakery")
        self.assertEqual(categorized[2]["category"], "meat")
    
    def test_calculate_category_totals(self):
        """Test calculating category totals."""
        categorized_items = [
            {"name": "Milk", "price": 3.99, "category": "dairy"},
            {"name": "Cheese", "price": 5.99, "category": "dairy"},
            {"name": "Bread", "price": 2.49, "category": "bakery"}
        ]
        
        totals = self.categorizer.calculate_category_totals(categorized_items)
        
        self.assertEqual(totals["dairy"], 9.98)
        self.assertEqual(totals["bakery"], 2.49)
    
    def test_get_category_summary(self):
        """Test getting comprehensive category summary."""
        categorized_items = [
            {"name": "Milk", "price": 3.99, "category": "dairy"},
            {"name": "Cheese", "price": 5.99, "category": "dairy"},
            {"name": "Bread", "price": 2.49, "category": "bakery"}
        ]
        
        summary = self.categorizer.get_category_summary(categorized_items)
        
        self.assertEqual(summary["total_spending"], 12.47)
        self.assertEqual(summary["total_items"], 3)
        self.assertEqual(summary["categories"]["dairy"]["total"], 9.98)
        self.assertEqual(summary["categories"]["dairy"]["percentage"], 80.03)

class TestSpendingAnalyzer(unittest.TestCase):
    """Test spending analysis functionality."""
    
    def setUp(self):
        self.analyzer = SpendingAnalyzer()
    
    def test_analyze_spending_patterns(self):
        """Test spending pattern analysis."""
        category_summary = {
            "categories": {
                "dairy": {"total": 50.0, "percentage": 50.0, "item_count": 5},
                "meat": {"total": 30.0, "percentage": 30.0, "item_count": 3},
                "bakery": {"total": 20.0, "percentage": 20.0, "item_count": 2}
            },
            "total_spending": 100.0,
            "total_items": 10
        }
        
        analysis = self.analyzer.analyze_spending_patterns(category_summary)
        
        self.assertEqual(analysis["spending_concentration"], 100.0)  # All categories in top 3
        self.assertEqual(len(analysis["top_spending_categories"]), 3)
        self.assertEqual(analysis["top_spending_categories"][0][0], "dairy")
    
    def test_identify_anomalies(self):
        """Test anomaly detection."""
        items = [
            {"name": "Normal Item", "price": 5.0, "category": "other"},
            {"name": "Expensive Item", "price": 100.0, "category": "other"},
            {"name": "Cheap Item", "price": 0.05, "category": "other"}
        ]
        
        anomalies = self.analyzer.identify_anomalies(items)
        
        # Should detect both expensive and suspiciously cheap items
        self.assertGreater(len(anomalies), 0)
        anomaly_types = [a["type"] for a in anomalies]
        self.assertIn("expensive_item", anomaly_types)
        self.assertIn("suspiciously_cheap", anomaly_types)
    
    def test_generate_spending_insights(self):
        """Test spending insights generation."""
        category_summary = {
            "categories": {
                "dairy": {"total": 50.0, "percentage": 50.0, "item_count": 5},
                "meat": {"total": 30.0, "percentage": 30.0, "item_count": 3}
            },
            "total_spending": 100.0,
            "total_items": 8
        }
        
        analysis = {
            "top_spending_categories": [("dairy", {"total": 50.0, "percentage": 50.0})],
            "spending_concentration": 80.0,
            "overspending_alerts": [],
            "low_spending_categories": [],
            "total_categories": 2
        }
        
        insights = self.analyzer.generate_spending_insights(category_summary, analysis)
        
        self.assertGreater(len(insights), 0)
        self.assertTrue(any("dairy" in insight for insight in insights))

class TestReceiptAnalyzer(unittest.TestCase):
    """Test main receipt analyzer integration."""
    
    def setUp(self):
        # Mock the LLM advisor to avoid API calls during testing
        with patch('src.receipt_analyzer.LLMAdvisor'):
            self.analyzer = ReceiptAnalyzer(api_key="fake_key")
    
    def test_get_summary_report(self):
        """Test summary report generation."""
        results = {
            "receipt_info": {
                "merchant": "Test Store",
                "date": "2024-01-15",
                "total": 50.0,
                "item_count": 5
            },
            "category_summary": {
                "categories": {
                    "dairy": {"total": 30.0, "percentage": 60.0, "item_count": 3},
                    "bakery": {"total": 20.0, "percentage": 40.0, "item_count": 2}
                },
                "total_spending": 50.0,
                "total_items": 5
            },
            "insights": ["Test insight"],
            "llm_advice": "Test advice"
        }
        
        report = self.analyzer.get_summary_report(results)
        
        self.assertIn("Test Store", report)
        self.assertIn("$50.00", report)
        self.assertIn("dairy", report)
        self.assertIn("Test insight", report)
        self.assertIn("Test advice", report)
    
    def test_error_handling(self):
        """Test error handling in analysis."""
        # Test with non-existent image
        results = self.analyzer.analyze_receipt("non_existent.jpg")
        
        self.assertIn("error", results)

def run_integration_test():
    """Run integration test with sample data."""
    print("Running integration test...")
    
    try:
        # Create sample receipt data
        sample_items = [
            {"name": "Milk", "price": 3.99, "quantity": 1},
            {"name": "Bread", "price": 2.49, "quantity": 1},
            {"name": "Chicken", "price": 8.99, "quantity": 1},
            {"name": "Apples", "price": 4.50, "quantity": 1}
        ]
        
        # Test categorizer
        categorizer = ExpenseCategorizer()
        categorized_items = categorizer.categorize_receipt_items(sample_items)
        category_summary = categorizer.get_category_summary(categorized_items)
        
        print(f"✅ Categorized {len(categorized_items)} items into {len(category_summary['categories'])} categories")
        
        # Test spending analyzer
        analyzer = SpendingAnalyzer()
        analysis = analyzer.analyze_spending_patterns(category_summary)
        insights = analyzer.generate_spending_insights(category_summary, analysis)
        
        print(f"✅ Generated {len(insights)} spending insights")
        print(f"✅ Spending concentration: {analysis['spending_concentration']}%")
        
        # Test main analyzer (without LLM)
        main_analyzer = ReceiptAnalyzer(api_key=None)
        report = main_analyzer.get_summary_report({
            'receipt_info': {'merchant': 'Test', 'total': 20.0, 'item_count': 4},
            'category_summary': category_summary,
            'insights': insights,
            'llm_advice': None
        })
        
        print("✅ Generated summary report")
        
        print("\n🎉 Integration test completed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Integration test failed: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Running AI-Powered Receipt Analyzer Tests")
    print("=" * 50)
    
    # Run unit tests
    print("\n1. Running unit tests...")
    unittest.main(argv=[''], exit=False, verbosity=2)
    
    # Run integration test
    print("\n2. Running integration test...")
    run_integration_test()
    
    print("\n" + "=" * 50)
    print("✅ All tests completed!")
