from .parse import parse_expression
from .func import generateToken, evaluate


def calc(calcul : str)  -> int:
    """
    Give the result of a calcul
    """
    tree, _ = parse_expression(generateToken(calcul))
    return evaluate(tree)

