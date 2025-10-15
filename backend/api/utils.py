import os
from dotenv import load_dotenv
from sympy import symbols, Eq, solve, diff, sympify,integrate
import re
from serpapi import GoogleSearch

load_dotenv()
SERPER_API_KEY = os.getenv("SERPER_API_KEY")

x = symbols('x')

def normalize_expression(expr: str) -> str:
    expr = expr.lower()
    expr = expr.replace("plus", "+").replace("minus", "-")
    expr = expr.replace("times", "*").replace("divided by", "/")
    expr = expr.replace(" ", "")
    return expr

def solve_algebra(question: str) -> str:
    match = re.search(r'([0-9x\+\-\*]+)=([0-9]+)', question.replace(' ', ''))
    if match:
        left = match.group(1)
        right = match.group(2)
        try:
            eq = Eq(sympify(left), sympify(right))
            sol = solve(eq, x)
            if sol:
                return f"x = {sol[0]}"
        except Exception:
            return None
    return None

def solve_derivative(question: str) -> str:
    match = re.search(r'derivative of (.+)', question.lower())
    if match:
        expr_str = normalize_expression(match.group(1))
        try:
            expr = sympify(expr_str)
            derivative = diff(expr, x)
            return str(derivative)
        except Exception:
            return None
    return None



def solve_integral(question: str) -> str:
    match = re.search(r'integral of (.+)', question.lower())
    if match:
        expr_str = normalize_expression(match.group(1))
        try:
            expr = sympify(expr_str)
            integral = integrate(expr, x)
            return str(integral)
        except Exception:
            return None
    return None


def query_web_mcp(question: str) -> str:
    if not SERPER_API_KEY:
        return "API key not found. Please set SERPER_API_KEY in .env"

    params = {
        "q": question,
        "api_key": SERPER_API_KEY
    }
    search = GoogleSearch(params)
    results = search.get_dict()

    # Extract answer snippet
    answer = results.get("answer_box", {}).get("snippet")
    if not answer:
        organic = results.get("organic_results", [])
        answer = organic[0].get("snippet", "No answer found.") if organic else "No answer found."
    return answer
