from api.utils import solve_algebra, solve_derivative, solve_integral, query_web_mcp

async def get_answer(question: str) -> str:
    # 1. Derivative
    derivative_answer = solve_derivative(question)
    if derivative_answer:
        return f"The derivative is: {derivative_answer}"

    # 2. Integral
    integral_answer = solve_integral(question)
    if integral_answer:
        return f"The integral is: {integral_answer} + C"

    # 3. Algebra
    algebra_answer = solve_algebra(question)
    if algebra_answer:
        return algebra_answer

    # 4. Web search fallback
    web_answer = query_web_mcp(question)
    if web_answer:
        return web_answer

    return "Sorry, I could not find an accurate answer."



