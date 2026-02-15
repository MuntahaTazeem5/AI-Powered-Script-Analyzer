# AI-Powered Receipt Analyzer with LLM Insights

An intelligent system that extracts information from receipt images using OCR, categorizes expenses, analyzes spending patterns, and provides personalized budgeting advice via AI.

## Features

- 🖼️ **Image Preprocessing**: Noise reduction, grayscale conversion, contrast enhancement, and thresholding
- 📝 **OCR Text Extraction**: Support for EasyOCR and Tesseract OCR engines
- 📊 **Automatic Categorization**: Classifies items into categories (dairy, meat, bakery, snacks, etc.)
- 💰 **Spending Analysis**: Calculates totals, percentages, and identifies spending patterns
- ⚠️ **Anomaly Detection**: Identifies unusual spending patterns and potential data issues
- 🤖 **AI Financial Advice**: Generates personalized budgeting recommendations using Google Gemini
- 🌐 **Web Interface**: User-friendly Streamlit app for easy interaction
- 📈 **Visualizations**: Charts and graphs for spending insights

## Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd AI-powered-script-Analayzer(LLM)
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env and add your Google API key
```

## Usage

### Web Interface (Recommended)

1. **Run the Streamlit app**
```bash
streamlit run app.py
```

2. **Open your browser** and navigate to `http://localhost:8501`

3. **Upload a receipt image** and click "Analyze Receipt"

### Command Line Interface

1. **Run the demo script**
```bash
python demo.py
```

2. **Test with sample data**
```bash
python demo.py --sample
```

### Python API

```python
from src.receipt_analyzer import ReceiptAnalyzer

# Initialize analyzer
analyzer = ReceiptAnalyzer(ocr_method='easyocr', api_key='your_google_api_key')

# Analyze a receipt
results = analyzer.analyze_receipt('path/to/receipt.jpg')

# Get summary report
report = analyzer.get_summary_report(results)
print(report)
```

## Project Structure

```
AI-powered-script-Analayzer(LLM)/
├── src/
│   ├── __init__.py
│   ├── image_processor.py      # Image preprocessing
│   ├── ocr_extractor.py        # OCR text extraction
│   ├── expense_categorizer.py  # Expense categorization
│   ├── spending_analyzer.py    # Spending analysis
│   ├── llm_advisor.py          # AI financial advice
│   └── receipt_analyzer.py     # Main orchestrator
├── app.py                      # Streamlit web interface
├── demo.py                     # Command line demo
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
└── README.md                  # This file
```

## Supported Image Formats

- PNG
- JPG/JPEG
- TIFF
- BMP

## OCR Methods

### EasyOCR (Recommended)
- Higher accuracy for receipts
- Better handling of different fonts and layouts
- No additional installation required

### Tesseract OCR
- Faster processing
- Requires Tesseract installation
- Good for clear, well-formatted receipts

## Categories

The system automatically categorizes items into:

- **Dairy**: Milk, cheese, yogurt, butter, etc.
- **Meat**: Chicken, beef, pork, fish, etc.
- **Bakery**: Bread, cakes, cookies, pastries, etc.
- **Snacks**: Chips, crackers, nuts, candy, etc.
- **Beverages**: Soda, juice, coffee, tea, etc.
- **Produce**: Fruits and vegetables
- **Frozen**: Frozen foods and meals
- **Household**: Cleaning supplies, paper products
- **Personal Care**: Toiletries, cosmetics
- **Other**: Items that don't fit other categories

## API Configuration

### Google Gemini API (Optional)

For AI-powered financial advice:

1. Get an API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Set the `GOOGLE_API_KEY` environment variable
3. The system will automatically generate personalized financial advice

## Output Formats

The analyzer provides:

1. **JSON Data**: Complete structured analysis results
2. **Text Report**: Human-readable summary
3. **Visual Charts**: Spending distribution and category breakdowns
4. **AI Insights**: Personalized financial recommendations

## Sample Output

```json
{
  "receipt_info": {
    "merchant": "SuperMart",
    "date": "2024-01-15",
    "total": 23.26,
    "item_count": 5
  },
  "items": [
    {
      "name": "Milk",
      "price": 3.99,
      "quantity": 1,
      "category": "dairy"
    }
  ],
  "category_summary": {
    "categories": {
      "dairy": {"total": 3.99, "percentage": 17.15, "item_count": 1}
    },
    "total_spending": 23.26,
    "total_items": 5
  },
  "insights": [
    "Your highest spending category is Dairy at $3.99 (17.15% of total)"
  ],
  "llm_advice": "Based on your spending patterns..."
}
```

## Testing

### With Sample Data
```bash
python demo.py --sample
```

### With Receipt Images
1. Create a `sample_receipts` directory
2. Add receipt images (PNG, JPG, etc.)
3. Run `python demo.py`

## Troubleshooting

### Common Issues

1. **OCR Accuracy**
   - Ensure good image quality
   - Try different OCR methods
   - Check image preprocessing

2. **Missing API Key**
   - Set `GOOGLE_API_KEY` environment variable
   - AI advice will be skipped without API key

3. **Memory Issues**
   - Resize large images before processing
   - Use smaller batch sizes for multiple receipts

## Performance Tips

- Use EasyOCR for better accuracy (slower)
- Use Tesseract for faster processing (less accurate)
- Preprocess images for better OCR results
- Resize large images before processing

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Acknowledgments

- [EasyOCR](https://github.com/JaidedAI/EasyOCR) for OCR functionality
- [Tesseract](https://github.com/tesseract-ocr/tesseract) for OCR support
- [Google Gemini](https://ai.google.dev/) for AI-powered insights
- [Streamlit](https://streamlit.io/) for the web interface
