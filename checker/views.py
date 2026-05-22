from django.http import JsonResponse
from django.shortcuts import render

from .models import CheckHistory
from .services import (
    check_algebraic_expression,
    check_derivative,
    check_differential_equation,
    check_equation_solution,
    check_integral,
    check_step_by_step,
    get_graph_data,
    simplify_expression as simplify_expr_service,
)


def home(request):
    recent_checks = CheckHistory.objects.all()[:10]
    stats = {
        'total': CheckHistory.objects.count(),
        'correct': CheckHistory.objects.filter(is_correct=True).count(),
        'incorrect': CheckHistory.objects.filter(is_correct=False).count(),
    }
    return render(request, 'checker/home.html', {'recent_checks': recent_checks, 'stats': stats})


def check_solution(request):
    result = None
    if request.method == 'POST':
        expression = request.POST.get('expression', '').strip()
        user_answer = request.POST.get('user_answer', '').strip()
        check_type = request.POST.get('check_type', 'algebra')
        steps_input = request.POST.get('steps', '').strip()

        if steps_input:
            steps_list = [s.strip() for s in steps_input.split('\n') if s.strip()]
            result = check_step_by_step(steps_list)
        elif check_type == 'algebra':
            result = check_algebraic_expression(expression, user_answer)
        elif check_type == 'equation':
            result = check_equation_solution(expression, user_answer)
        elif check_type == 'derivative':
            result = check_derivative(expression, user_answer)
        elif check_type == 'integral':
            result = check_integral(expression, user_answer)
        else:
            result = check_algebraic_expression(expression, user_answer)

        if expression and user_answer:
            CheckHistory.objects.create(
                expression=expression,
                user_answer=user_answer,
                correct_answer=result.correct_answer,
                is_correct=result.is_correct,
                category=check_type,
                steps=result.steps,
                error_step=result.error_step,
                recommendation=result.recommendation,
            )

    return render(request, 'checker/check.html', {'result': result})


def simplify_expression(request):
    result = None
    if request.method == 'POST':
        expression = request.POST.get('expression', '').strip()
        if expression:
            result = simplify_expr_service(expression)

    return render(request, 'checker/simplify.html', {'result': result})


def derivative_check(request):
    result = None
    if request.method == 'POST':
        expression = request.POST.get('expression', '').strip()
        user_answer = request.POST.get('user_answer', '').strip()
        if expression and user_answer:
            result = check_derivative(expression, user_answer)
            CheckHistory.objects.create(
                expression=expression,
                user_answer=user_answer,
                correct_answer=result.correct_answer,
                is_correct=result.is_correct,
                category='derivative',
                steps=result.steps,
                error_step=result.error_step,
                recommendation=result.recommendation,
            )

    return render(request, 'checker/derivative.html', {'result': result})


def integral_check(request):
    result = None
    if request.method == 'POST':
        expression = request.POST.get('expression', '').strip()
        user_answer = request.POST.get('user_answer', '').strip()
        if expression and user_answer:
            result = check_integral(expression, user_answer)
            CheckHistory.objects.create(
                expression=expression,
                user_answer=user_answer,
                correct_answer=result.correct_answer,
                is_correct=result.is_correct,
                category='integral',
                steps=result.steps,
                error_step=result.error_step,
                recommendation=result.recommendation,
            )

    return render(request, 'checker/integral.html', {'result': result})


def equation_check(request):
    result = None
    if request.method == 'POST':
        expression = request.POST.get('expression', '').strip()
        user_answer = request.POST.get('user_answer', '').strip()
        if expression and user_answer:
            result = check_equation_solution(expression, user_answer)
            CheckHistory.objects.create(
                expression=expression,
                user_answer=user_answer,
                correct_answer=result.correct_answer,
                is_correct=result.is_correct,
                category='equation',
                steps=result.steps,
                error_step=result.error_step,
                recommendation=result.recommendation,
            )

    return render(request, 'checker/equation.html', {'result': result})


def graph_view(request):
    graph_data = None
    expression = ''
    if request.method == 'POST':
        expression = request.POST.get('expression', '').strip()
        x_min = float(request.POST.get('x_min', -10))
        x_max = float(request.POST.get('x_max', 10))
        if expression:
            graph_data = get_graph_data(expression, x_min, x_max)

    return render(request, 'checker/graph.html', {
        'graph_data': graph_data,
        'expression': expression,
    })


def differential_check(request):
    result = None
    if request.method == 'POST':
        expression = request.POST.get('expression', '').strip()
        user_answer = request.POST.get('user_answer', '').strip()
        if expression and user_answer:
            result = check_differential_equation(expression, user_answer)
            CheckHistory.objects.create(
                expression=expression,
                user_answer=user_answer,
                correct_answer=result.correct_answer,
                is_correct=result.is_correct,
                category='differential',
                steps=result.steps,
                error_step=result.error_step,
                recommendation=result.recommendation,
            )

    return render(request, 'checker/differential.html', {'result': result})


def about(request):
    return render(request, 'checker/about.html')
