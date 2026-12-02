
import ast
import operator
import math


# Allowed mathematical operators
allowed_operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos
}


def evaluate_node(node):

    # Case 1: Number
    if isinstance(node, ast.Constant):

        if isinstance(node.value, bool) or not isinstance(node.value, (int, float)):
            raise ValueError("Only numeric values are allowed")

        return node.value

    # Case 2: Binary operations (+, -, *, /, **, %)
    elif isinstance(node, ast.BinOp):

        left = evaluate_node(node.left)
        right = evaluate_node(node.right)

        operator_type = type(node.op)

        if operator_type not in allowed_operators:
            raise ValueError("Unsupported mathematical operator")

        if operator_type in (ast.Pow,):
            if abs(right) > 1000 or abs(left) > 1e100:
                raise ValueError("Power operation is too large")

        result = allowed_operators[operator_type](left, right)

        return result

    # Case 3: Unary operations (+5, -5)
    elif isinstance(node, ast.UnaryOp):

        operator_type = type(node.op)

        if operator_type not in allowed_operators:
            raise ValueError("Unsupported unary operator")

        operand = evaluate_node(node.operand)

        return allowed_operators[operator_type](operand)

    else:
        raise ValueError("Invalid mathematical expression")


def calculator(expression: str):

    if not expression or not expression.strip():
        raise ValueError("Expression cannot be empty")

    if len(expression) > 200:
        raise ValueError("Expression is too long")

    try:
        tree = ast.parse(expression, mode="eval")

        result = evaluate_node(tree.body)

        if isinstance(result, complex) or not math.isfinite(result):
            raise ValueError("Result must be a finite real number")

        return result

    except ZeroDivisionError:
        raise ValueError("Cannot divide by zero")

    except (SyntaxError, OverflowError, TypeError) as error:
        raise ValueError(f"Invalid calculation: {error}") from error
