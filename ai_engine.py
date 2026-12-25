
import os
import re
import pandas as pd

from dotenv import load_dotenv
from openai import OpenAI
from openai import RateLimitError, APIError, AuthenticationError

from chatbot import answer_question

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("OPENAI_MODEL", "gpt-6.3-astra")

REVENUE = "Total Revenue (USD millions)"
INCOME = "Net Income (USD millions)"
ASSETS = "Total Assets (USD millions)"
LIABILITIES = "Total Liabilities (USD millions)"
CASH = "Cash Flow from Operating Activities (USD millions)"


def get_fallback_answer(question, df):

    q = question.lower()

    companies = {
        "microsoft": "Microsoft",
        "msft": "Microsoft",
        "tesla": "Tesla",
        "apple": "Apple"
    }

    company = next(
        (v for k, v in companies.items() if k in q),
        None
    )

    years = re.findall(r"20(?:2[3-9]|3\d)", q)
    year = int(years[0]) if years else int(df["Fiscal Year"].max())

    metric_map = {
        "revenue": REVENUE,
        "sales": REVENUE,
        "net income": INCOME,
        "profit": INCOME,
        "assets": ASSETS,
        "liabilities": LIABILITIES,
        "cash flow": CASH,
        "operating cash": CASH
    }

    metric = next(
        (v for k, v in metric_map.items() if k in q),
        None
    )

    if "profit margin" in q:
        metric = "profit_margin"

    if "growth" in q:
        metric = "growth"

    if "compare" in q or "comparison" in q:
        if metric is None:
            metric = REVENUE

        rows = df[df["Fiscal Year"] == year]

        if rows.empty:
            return f"No data found for FY {year}."

        result = [f"## Company comparison — FY {year}"]

        for _, row in rows.iterrows():
            result.append(
                f"- **{row['Company']}:** "
                f"${row[metric]:,.2f} million"
            )

        return "\n".join(result)

    if metric is None:
        return (
            "I can help you analyze your financial dataset.\n\n"
            "**Try asking:**\n"
            "- What is Microsoft's revenue in 2025?\n"
            "- Compare revenue in 2025.\n"
            "- What is Tesla's profit margin?\n"
            "- Show Apple's net income.\n"
            "- Explain Microsoft's revenue growth."
        )

    rows = df[df["Fiscal Year"] == year].copy()

    if company:
        rows = rows[rows["Company"] == company]

    if rows.empty:
        return "No matching company or fiscal year was found."

    if metric == "growth":

        if not company:
            return "Please mention a company to calculate its growth."

        history = df[df["Company"] == company].sort_values(
            "Fiscal Year"
        )

        history["Revenue Growth (%)"] = (
            history[REVENUE].pct_change() * 100
        )

        match = history[history["Fiscal Year"] == year]

        if match.empty or pd.isna(
            match.iloc[0]["Revenue Growth (%)"]
        ):
            return "Growth data is unavailable for that year."

        growth = match.iloc[0]["Revenue Growth (%)"]

        return (
            f"## {company} revenue growth — FY {year}\n\n"
            f"Revenue growth: **{growth:.2f}%**\n\n"
            "This measures the percentage change in revenue "
            "compared with the previous fiscal year."
        )

    if metric == "profit_margin":

        result = []

        for _, row in rows.iterrows():

            margin = row[INCOME] / row[REVENUE] * 100

            result.append(
                f"- **{row['Company']}:** {margin:.2f}%"
            )

        return (
            f"## Net profit margin — FY {year}\n\n"
            + "\n".join(result)
            + "\n\nFormula: Net Income / Revenue × 100."
        )

    result = []

    for _, row in rows.iterrows():

        result.append(
            f"- **{row['Company']}:** "
            f"${row[metric]:,.2f} million"
        )

    return (
        f"## Financial result — FY {year}\n\n"
        + "\n".join(result)
    )


def generate_ai_answer(question, df, history=None):

    if not API_KEY:
        return get_fallback_answer(question, df), "Python financial engine"

    try:

        client = OpenAI(
            api_key=API_KEY,
            max_retries=0
        )

        context = df.to_json(
            orient="records",
            indent=2
        )

        conversation = []

        if history:
            for message in history[-8:]:
                if message["role"] in ["user", "assistant"]:
                    conversation.append({
                        "role": message["role"],
                        "content": message["content"]
                    })

        conversation.append({
            "role": "user",
            "content": question
        })

        response = client.responses.create(
            model=MODEL,
            instructions=(
                "You are the GFC Financial Assistant. "
                "Use only the supplied CSV financial data. "
                "Never invent financial figures. "
                "Values are in USD millions. "
                "Explain calculations and trends clearly. "
                "Do not give personalized investment advice.\n\n"
                "DATASET:\n" + context
            ),
            input=conversation,
            max_output_tokens=700
        )

        return response.output_text.strip(), "AI-powered response"

    except RateLimitError as error:

        if getattr(error, "code", None) == "credit_balance_exhausted":
            return (
                get_fallback_answer(question, df),
                "Python financial engine — API credits exhausted"
            )

        return (
            get_fallback_answer(question, df),
            "Python financial engine — API limit reached"
        )

    except AuthenticationError:
        return (
            get_fallback_answer(question, df),
            "Python financial engine — API authentication issue"
        )

    except APIError:
        return (
            get_fallback_answer(question, df),
            "Python financial engine — AI service unavailable"
        )

    except Exception:
        return (
            get_fallback_answer(question, df),
            "Python financial engine — fallback mode"
        )
