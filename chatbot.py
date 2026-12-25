
import pandas as pd

DATA_FILE = "GFC_Financial_Data_2023_2025.csv"

REVENUE = "Total Revenue (USD millions)"
INCOME = "Net Income (USD millions)"
ASSETS = "Total Assets (USD millions)"
LIABILITIES = "Total Liabilities (USD millions)"
CASH_FLOW = "Cash Flow from Operating Activities (USD millions)"

COMPANIES = {
    "microsoft": "Microsoft",
    "ms": "Microsoft",
    "tesla": "Tesla",
    "apple": "Apple"
}

METRICS = {
    "revenue": REVENUE,
    "sales": REVENUE,
    "net income": INCOME,
    "profit": INCOME,
    "assets": ASSETS,
    "liabilities": LIABILITIES,
    "cash flow": CASH_FLOW,
    "operating cash flow": CASH_FLOW
}


def load_data():
    df = pd.read_csv(DATA_FILE)
    df["Fiscal Year"] = pd.to_numeric(
        df["Fiscal Year"], errors="coerce"
    )
    return df


def identify_company(query):
    query = query.lower()

    for keyword, company in COMPANIES.items():
        if keyword in query:
            return company

    return None


def identify_year(query):
    for year in [2023, 2024, 2025]:
        if str(year) in query:
            return year

    return None


def identify_metric(query):
    query = query.lower()

    for keyword in sorted(METRICS, key=len, reverse=True):
        if keyword in query:
            return METRICS[keyword]

    return None


def get_company_data(df, company, year):
    result = df[
        (df["Company"] == company) &
        (df["Fiscal Year"] == year)
    ]

    if result.empty:
        return None

    return result.iloc[0]


def calculate_growth(df, company, metric, year):
    current = get_company_data(df, company, year)
    previous = get_company_data(df, company, year - 1)

    if current is None or previous is None:
        return None

    old_value = previous[metric]
    new_value = current[metric]

    if pd.isna(old_value) or pd.isna(new_value) or old_value == 0:
        return None

    return ((new_value - old_value) / abs(old_value)) * 100


def calculate_ratio(df, company, year, ratio_type):
    row = get_company_data(df, company, year)

    if row is None:
        return None

    if ratio_type == "profit margin":
        numerator = row[INCOME]
        denominator = row[REVENUE]
    else:
        numerator = row[LIABILITIES]
        denominator = row[ASSETS]

    if pd.isna(numerator) or pd.isna(denominator) or denominator == 0:
        return None

    return (numerator / denominator) * 100


def answer_question(query, df=None):
    if df is None:
        df = load_data()

    q = query.lower()

    if any(word in q for word in ["help", "examples"]):
        return """
### You can ask me:

1. What is Microsoft's revenue in 2025?
2. Show Tesla's net income in 2024.
3. What are Apple's total assets in 2023?
4. What was Microsoft's revenue growth in 2025?
5. What is Apple's profit margin in 2024?
6. What is Tesla's liabilities-to-assets ratio?
7. Compare revenue in 2025.
8. Compare net income growth in 2025.
9. Show Apple's operating cash flow in 2025.
"""

    company = identify_company(q)

    is_comparison = (
        "compare" in q or "comparison" in q
    )

    year = identify_year(q)

    if company is None and not is_comparison:
        return "Please mention Microsoft, Tesla, or Apple."

    if year is None:
        if company:
            available = df[df["Company"] == company]["Fiscal Year"]
        else:
            available = df["Fiscal Year"]

        year = int(available.max())

    # Growth analysis
    if "growth" in q or "yoy" in q or "year over year" in q:

        metric = INCOME if "net income" in q else REVENUE

        if is_comparison:
            lines = [f"{metric} growth comparison for FY {year}:"]

            for name in df["Company"].unique():
                growth = calculate_growth(
                    df, name, metric, year
                )

                if growth is None:
                    lines.append(f"- {name}: Not available")
                else:
                    lines.append(f"- {name}: {growth:.2f}%")

            return "\n".join(lines)

        growth = calculate_growth(
            df, company, metric, year
        )

        if growth is None:
            return (
                f"Growth unavailable for {company} in FY {year}. "
                "Previous-year data may be missing."
            )

        return (
            f"{company}'s {metric} growth in FY {year} "
            f"was {growth:.2f}% compared with FY {year - 1}."
        )

    # Profit margin
    if "margin" in q or "profitability" in q:

        ratio = calculate_ratio(
            df, company, year, "profit margin"
        )

        if ratio is None:
            return "Profit margin data is unavailable."

        return (
            f"{company}'s net profit margin in FY {year} "
            f"was {ratio:.2f}%."
        )

    # Liabilities to assets ratio
    if (
        "liabilities-to-assets" in q
        or "liabilities to assets" in q
    ):

        ratio = calculate_ratio(
            df, company, year, "liabilities-to-assets"
        )

        if ratio is None:
            return "Liabilities-to-assets ratio is unavailable."

        return (
            f"{company}'s liabilities-to-assets ratio in FY {year} "
            f"was {ratio:.2f}%."
        )

    # Metric identification
    metric = identify_metric(q)

    if is_comparison:

        if metric is None:
            metric = REVENUE

        result = df[df["Fiscal Year"] == year]

        if result.empty:
            return f"No data available for FY {year}."

        lines = [f"{metric} comparison for FY {year}:"]

        for _, row in result.iterrows():
            lines.append(
                f"- {row['Company']}: "
                f"${row[metric]:,.2f} million"
            )

        return "\n".join(lines)

    if metric is None:
        return (
            "Please specify a metric: revenue, net income, "
            "assets, liabilities, cash flow, growth, or profit margin."
        )

    row = get_company_data(df, company, year)

    if row is None:
        return f"No data found for {company} in FY {year}."

    return (
        f"{company}'s {metric} in FY {year} "
        f"was ${row[metric]:,.2f} million."
    )
