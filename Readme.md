# GFC Financial Intelligence

An interactive financial analytics dashboard and hybrid AI chatbot built using Python, Streamlit and Pandas.

## Features

- Financial analysis of Microsoft, Tesla and Apple.
- Financial KPIs: Revenue, Net Income, Assets, Liabilities and Operating Cash Flow.
- Year-over-year growth calculations.
- Profit margin and financial ratio analysis.
- Interactive company comparison.
- Glassmorphism-inspired dashboard UI.
- Hybrid AI chatbot with Python-based fallback responses.
- Downloadable financial reports.

## Technology Stack

- Python
- Streamlit
- Pandas
- Plotly
- OpenAI API
- Python-dotenv

## Dataset

Financial data covering fiscal years 2023–2025.

All financial values are represented in USD millions.

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/GFC-Financial-Intelligence.git
cd GFC-Financial-Intelligence
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Configure your `.env` file if you want to enable OpenAI API functionality:

```text
OPENAI_API_KEY=your_api_key
OPENAI_MODEL=your_supported_model
```

Run the application:

```bash
python -m streamlit run app.py
```

## AI Availability

The application includes a Python-based financial response engine that can operate without OpenAI API credits.

## Disclaimer

This is an educational financial analytics prototype, not an investment advisory platform.
