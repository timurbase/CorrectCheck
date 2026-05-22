from dataclasses import dataclass, field
from typing import Any

import sympy as sp
from sympy import (
    Derivative,
    Eq,
    Function,
    Integral,
    Symbol,
    dsolve,
    integrate,
    simplify,
    solve,
    symbols,
)
from sympy.parsing.sympy_parser import (
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)

TRANSFORMATIONS = standard_transformations + (implicit_multiplication_application,)

x, y, z, t = symbols('x y z t')


@dataclass(frozen=True)
class CheckResult:
    is_correct: bool
    user_answer: str
    correct_answer: str
    steps: list[str] = field(default_factory=list)
    error_step: int | None = None
    recommendation: str = ''
    latex_correct: str = ''
    latex_user: str = ''


def safe_parse(expr_str: str) -> Any:
    expr_str = expr_str.strip()
    try:
        return parse_expr(expr_str, transformations=TRANSFORMATIONS)
    except Exception:
        return None


def check_algebraic_expression(expression: str, user_answer: str) -> CheckResult:
    expr = safe_parse(expression)
    user_expr = safe_parse(user_answer)

    if expr is None or user_expr is None:
        return CheckResult(
            is_correct=False,
            user_answer=user_answer,
            correct_answer='Ifodani parse qilib bo\'lmadi',
            recommendation='Ifodani to\'g\'ri formatda kiriting. Masalan: x**2 + 2*x + 1',
        )

    simplified = simplify(expr)
    is_correct = simplify(user_expr - simplified) == 0

    steps = [
        f"Berilgan ifoda: {sp.latex(expr)}",
        f"Soddalashtirilgan: {sp.latex(simplified)}",
        f"Sizning javobingiz: {sp.latex(user_expr)}",
    ]

    recommendation = ''
    if not is_correct:
        recommendation = (
            f"To'g'ri javob: {sp.latex(simplified)}. "
            "Algebraik amallarni qaytadan tekshiring."
        )

    return CheckResult(
        is_correct=is_correct,
        user_answer=str(user_expr),
        correct_answer=str(simplified),
        steps=steps,
        error_step=3 if not is_correct else None,
        recommendation=recommendation,
        latex_correct=sp.latex(simplified),
        latex_user=sp.latex(user_expr),
    )


def check_equation_solution(equation_str: str, user_answer: str) -> CheckResult:
    try:
        if '=' in equation_str:
            left, right = equation_str.split('=', 1)
            left_expr = safe_parse(left)
            right_expr = safe_parse(right)
            if left_expr is None or right_expr is None:
                raise ValueError("Parse xatosi")
            eq = Eq(left_expr, right_expr)
        else:
            expr = safe_parse(equation_str)
            if expr is None:
                raise ValueError("Parse xatosi")
            eq = Eq(expr, 0)

        solutions = solve(eq, x)
        solutions_set = set(solutions)

        user_vals = [safe_parse(s.strip()) for s in user_answer.split(',')]
        user_set = {v for v in user_vals if v is not None}

        is_correct = solutions_set == user_set

        steps = [
            f"Tenglama: {sp.latex(eq)}",
            f"Yechimlar: {', '.join(sp.latex(s) for s in solutions)}",
            f"Sizning javobingiz: {user_answer}",
        ]

        recommendation = ''
        if not is_correct:
            recommendation = (
                f"To'g'ri yechimlar: {', '.join(str(s) for s in solutions)}. "
                "Tenglamani qaytadan yeching."
            )

        return CheckResult(
            is_correct=is_correct,
            user_answer=user_answer,
            correct_answer=', '.join(str(s) for s in solutions),
            steps=steps,
            error_step=3 if not is_correct else None,
            recommendation=recommendation,
            latex_correct=', '.join(sp.latex(s) for s in solutions),
            latex_user=user_answer,
        )
    except Exception as e:
        return CheckResult(
            is_correct=False,
            user_answer=user_answer,
            correct_answer=f'Xato: {e}',
            recommendation='Tenglamani to\'g\'ri formatda kiriting. Masalan: x**2 - 4 = 0',
        )


def check_derivative(expression: str, user_answer: str) -> CheckResult:
    expr = safe_parse(expression)
    user_expr = safe_parse(user_answer)

    if expr is None:
        return CheckResult(
            is_correct=False,
            user_answer=user_answer,
            correct_answer='Ifodani parse qilib bo\'lmadi',
            recommendation='Ifodani to\'g\'ri formatda kiriting.',
        )

    correct = sp.diff(expr, x)
    is_correct = user_expr is not None and simplify(user_expr - correct) == 0

    steps = [
        f"f(x) = {sp.latex(expr)}",
        f"f'(x) = {sp.latex(correct)}",
        f"Sizning javobingiz: {sp.latex(user_expr) if user_expr else user_answer}",
    ]

    recommendation = ''
    if not is_correct:
        recommendation = (
            f"To'g'ri hosila: {sp.latex(correct)}. "
            "Differensiallash qoidalarini tekshiring."
        )

    return CheckResult(
        is_correct=is_correct,
        user_answer=user_answer,
        correct_answer=str(correct),
        steps=steps,
        error_step=3 if not is_correct else None,
        recommendation=recommendation,
        latex_correct=sp.latex(correct),
        latex_user=sp.latex(user_expr) if user_expr else user_answer,
    )


def check_integral(expression: str, user_answer: str) -> CheckResult:
    expr = safe_parse(expression)
    user_expr = safe_parse(user_answer)

    if expr is None:
        return CheckResult(
            is_correct=False,
            user_answer=user_answer,
            correct_answer='Ifodani parse qilib bo\'lmadi',
            recommendation='Ifodani to\'g\'ri formatda kiriting.',
        )

    correct = integrate(expr, x)
    diff_check = simplify(sp.diff(user_expr, x) - expr) == 0 if user_expr else False

    steps = [
        f"∫ {sp.latex(expr)} dx",
        f"Natija: {sp.latex(correct)} + C",
        f"Sizning javobingiz: {sp.latex(user_expr) if user_expr else user_answer}",
        "Tekshiruv: d/dx(javob) = original ifoda" if diff_check else "",
    ]
    steps = [s for s in steps if s]

    recommendation = ''
    if not diff_check:
        recommendation = (
            f"To'g'ri integral: {sp.latex(correct)} + C. "
            "Integrallash qoidalarini tekshiring."
        )

    return CheckResult(
        is_correct=diff_check,
        user_answer=user_answer,
        correct_answer=f"{correct} + C",
        steps=steps,
        error_step=3 if not diff_check else None,
        recommendation=recommendation,
        latex_correct=sp.latex(correct) + " + C",
        latex_user=sp.latex(user_expr) if user_expr else user_answer,
    )


def simplify_expression(expression: str) -> CheckResult:
    expr = safe_parse(expression)

    if expr is None:
        return CheckResult(
            is_correct=False,
            user_answer=expression,
            correct_answer='Ifodani parse qilib bo\'lmadi',
            recommendation='Ifodani to\'g\'ri formatda kiriting.',
        )

    simplified = simplify(expr)
    factored = sp.factor(expr)
    expanded = sp.expand(expr)

    steps = [
        f"Original: {sp.latex(expr)}",
        f"Soddalashtirilgan: {sp.latex(simplified)}",
        f"Faktorizatsiya: {sp.latex(factored)}",
        f"Yoyilgan: {sp.latex(expanded)}",
    ]

    return CheckResult(
        is_correct=True,
        user_answer=expression,
        correct_answer=str(simplified),
        steps=steps,
        latex_correct=sp.latex(simplified),
        latex_user=sp.latex(expr),
    )


def check_step_by_step(steps_list: list[str]) -> CheckResult:
    if len(steps_list) < 2:
        return CheckResult(
            is_correct=False,
            user_answer='',
            correct_answer='',
            recommendation='Kamida 2 qadam kiriting.',
        )

    parsed_steps = []
    for step in steps_list:
        parsed = safe_parse(step)
        if parsed is None:
            return CheckResult(
                is_correct=False,
                user_answer=step,
                correct_answer='Parse xatosi',
                recommendation=f'"{step}" ni parse qilib bolmadi.',
            )
        parsed_steps.append(parsed)

    error_at = None
    step_results = []

    for i in range(1, len(parsed_steps)):
        prev = parsed_steps[i - 1]
        curr = parsed_steps[i]
        is_equiv = simplify(prev - curr) == 0
        correct_mark = "✓ To'g'ri"
        wrong_mark = "✗ Xato!"
        mark = correct_mark if is_equiv else wrong_mark
        step_results.append(f"Qadam {i} → {i+1}: {mark}")
        if not is_equiv and error_at is None:
            error_at = i + 1

    all_correct = error_at is None
    recommendation = ''
    if not all_correct:
        recommendation = (
            f"Qadam {error_at} da xato topildi. "
            "Bu qadamdagi algebraik amalni tekshiring."
        )

    return CheckResult(
        is_correct=all_correct,
        user_answer=steps_list[-1],
        correct_answer=str(parsed_steps[0]),
        steps=step_results,
        error_step=error_at,
        recommendation=recommendation,
    )


def check_differential_equation(equation_str: str, user_answer: str) -> CheckResult:
    try:
        f = Function('f')
        eq_expr = safe_parse(equation_str)
        if eq_expr is None:
            raise ValueError("Parse xatosi")

        ode = Eq(eq_expr, 0)
        solution = dsolve(ode, f(x))

        user_expr = safe_parse(user_answer)
        steps = [
            f"Differensial tenglama: {sp.latex(ode)}",
            f"Yechim: {sp.latex(solution)}",
            f"Sizning javobingiz: {sp.latex(user_expr) if user_expr else user_answer}",
        ]

        return CheckResult(
            is_correct=False,
            user_answer=user_answer,
            correct_answer=str(solution),
            steps=steps,
            recommendation="Differensial tenglamalar tekshiruvi bazaviy darajada ishlaydi.",
            latex_correct=sp.latex(solution),
            latex_user=sp.latex(user_expr) if user_expr else user_answer,
        )
    except Exception as e:
        return CheckResult(
            is_correct=False,
            user_answer=user_answer,
            correct_answer=f'Xato: {e}',
            recommendation=(
                "Differensial tenglamani to'g'ri formatda kiriting. "
                "Masalan: f(x).diff(x) - f(x)"
            ),
        )


def get_graph_data(expression: str, x_min: float = -10, x_max: float = 10, points: int = 200) -> dict:
    expr = safe_parse(expression)
    if expr is None:
        return {'error': 'Ifodani parse qilib bo\'lmadi'}

    func = sp.lambdify(x, expr, modules=['numpy'])
    import numpy as np

    x_vals = np.linspace(x_min, x_max, points)
    try:
        y_vals = func(x_vals)
        y_vals = np.where(np.isfinite(y_vals), y_vals, None)
    except Exception:
        return {'error': 'Funksiyani hisoblashda xato'}

    return {
        'x_values': x_vals.tolist(),
        'y_values': [float(v) if v is not None and np.isfinite(v) else None for v in y_vals],
        'expression': str(expr),
        'latex': sp.latex(expr),
    }
