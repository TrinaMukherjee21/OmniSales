# 🌐 OmniSales CRM Intelligence Platform

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)
![ML](https://img.shields.io/badge/ML-Scikit--learn-orange.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 📋 Overview

**OmniSales** is an advanced Customer Relationship Management (CRM) system powered by artificial intelligence and machine learning algorithms. The platform analyzes retail transaction data to deliver actionable insights, customer segmentation, and predictive analytics for data-driven business decisions.

## ✨ Key Features

### 🎯 Customer Segmentation
- **K-Means Clustering Algorithm** identifies distinct customer groups
- Segments include:
  - 💎 **High-Value Customers**: Top spenders driving revenue
  - 🛒 **Regular Shoppers**: Consistent, loyal customer base
  - ⚠️ **New/At-Risk**: Customers requiring attention and engagement

### 🔮 Predictive Analytics
- **Decision Tree Classifier** forecasts next purchase behavior
- Analyzes transaction history and spending patterns
- Provides personalized product recommendations
- Enables proactive marketing strategies

### 📊 Real-Time Dashboards
- Live metrics tracking:
  - 💰 Total Revenue with growth indicators
  - 👥 Active Customer count
  - ⭐ Average customer ratings
  - 🛒 Transaction volumes
- Interactive sales trend visualization with scrollable charts
- Dynamic insights and recommendations

### 🔍 Pattern Recognition
- Identifies product bundling opportunities
- Analyzes purchasing patterns across customer segments
- Discovers cross-selling and upselling opportunities

### 📈 System Health Monitoring
- Model performance evaluation metrics
- Data quality assessments
- System reliability tracking

## 🛠️ Technology Stack

- **Frontend**: Streamlit (Interactive Web UI)
- **Backend**: Python 3.8+
- **Data Processing**: Pandas, NumPy
- **Machine Learning**: Scikit-learn
  - K-Means Clustering
  - Decision Tree Classifier
- **Data Visualization**: Streamlit Charts, Custom CSS
- **Styling**: Custom CSS with gradient animations

## 📁 Project Structure

```
CRM/
│
├── main_app.py              # Main Streamlit application
├── analytics.py             # ML models and data processing
├── model_evaluation.py      # Performance metrics
├── dummy_dataset.py         # Dataset generator
├── retail_data.csv          # Transaction data
└── README.md               # Project documentation
```

## 🚀 Getting Started

### Prerequisites

```bash
Python 3.8 or higher
pip (Python package manager)
```

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd CRM
```

2. **Install dependencies**
```bash
pip install streamlit pandas scikit-learn numpy
```

3. **Run the application**
```bash
streamlit run main_app.py
```

4. **Access the dashboard**
```
Open your browser and navigate to: http://localhost:8501
```

## 📊 Data Schema

The platform analyzes retail transaction data with the following structure:

| Column | Type | Description |
|--------|------|-------------|
| CustomerID | Integer | Unique customer identifier |
| Gender | String | Customer gender |
| Product | String | Product name |
| Category | String | Product category |
| PaymentMode | String | Payment method used |
| Price | Float | Transaction amount |
| Rating | Integer | Customer rating (1-5) |
| TransactionDate | Date | Date of transaction |

## 🎨 Features Breakdown

### 🏠 Home Page
- Animated OmniSales logo with gradient effects
- Hero section with platform overview
- Live business metrics with delta indicators
- Feature cards showcasing capabilities
- Sales activity trend with scrollable chart
- Today's insights with actionable recommendations

### 👥 Customer Lab
- Market segmentation visualization
- Targeted customer lists for marketing
- Detailed customer profiles with spending patterns

### 🔮 AI Predictor
- Customer-specific purchase predictions
- Interactive prediction interface
- Success animations and notifications

### 📊 System Health
- Model evaluation metrics
- Performance statistics
- Data quality indicators

## 🎯 Use Cases

1. **Marketing Teams**: Identify high-value customers for targeted campaigns
2. **Sales Teams**: Predict customer needs and personalize outreach
3. **Product Teams**: Discover bundli  t ng opportunities and product affinities
4. **Management**: Monitor business performance with real-time dashboards
5. **Customer Success**: Identify at-risk customers for retention efforts

## 🔧 Configuration

The application uses custom CSS for styling. Theme colors can be modified in `main_app.py`:

```python
Primary Gradient: #667eea → #764ba2
Secondary Gradient: #f093fb → #4facfe
```

## 📈 Future Enhancements

- [ ] Advanced recommendation engine
- [ ] Customer lifetime value prediction
- [ ] Churn prediction models
- [ ] A/B testing framework
- [ ] Email campaign integration
- [ ] Mobile responsive design
- [ ] Export reports functionality
- [ ] Multi-language support

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.

## 👥 Authors

OmniSales Development Team

## 📞 Support

For support and queries, please open an issue in the repository.

---

**Made with ❤️ using Python and Streamlit**
