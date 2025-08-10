

def delete_space(string : str) -> str:
    result = ""
    for c in string:
        if c != " ":
            result+=c
    return result

def generateToken(calcul : str) -> list:
    calcul = delete_space(calcul)
    result = []
    for c in calcul:
        result.append(c)
    return result

def evaluate(node):
    if node.left is None and node.right is None:
        return node.value

    left_val = evaluate(node.left)
    right_val = evaluate(node.right)

    op = node.value
    match op:
        case "+":
            return left_val + right_val
        case "-":
            return left_val - right_val 
        case "*":
            return left_val * right_val 
        case "/":
            if right_val == 0:
                raise ZeroDivisionError("Division by 0")
            else:
                return left_val / right_val 
        case _:
            raise ValueError(f"Operator {op} doesn't exist")