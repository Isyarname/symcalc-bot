from sympy import *
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application

def to_str(expr):
    return str(expr).replace("I", "i").replace("E", "e").replace("**", "^")

def calculate(text):
    text = text.replace("^", "**")

    local_dict = {
        'e': E, 'i': I,
        'tg': tan, 'ctg': cot,
        'arcsin': asin, 'arccos': acos,
        'arctg': atan, 'arctan': atan,
        'arcctg': acot, 'arccot': acot,
        'Re': re, 'Im': im
    }

    transformations = standard_transformations + (implicit_multiplication_application,)
    ans = parse_expr(text, local_dict=local_dict, transformations=transformations)

    try:
        approx = ans.evalf(6)
    except Exception:
        approx = ans

    if isinstance(ans, exp):
        ans = re(ans) + I * im(ans)

    return to_str(ans), to_str(approx)
