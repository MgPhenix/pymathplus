from .node import Node

def parse_expression(tokens):
    node, tokens = parse_term(tokens)
    while tokens and tokens[0] in ('+', '-'):
        op = tokens.pop(0)
        right, tokens = parse_term(tokens)
        node = Node(op,node,right)
    return node, tokens

def parse_term(tokens):
    node, tokens = parse_factor(tokens)
    while tokens and tokens[0] in ('*', '/'):
        op = tokens.pop(0)
        right, tokens = parse_term(tokens)
        node = Node(op,node,right)
    return node, tokens

def parse_factor(tokens):
    token = tokens.pop(0)
    if token.isdigit():
        return Node(int(token)), tokens
    elif token == "(":
        node, tokens = parse_expression(tokens)
        tokens.pop(0)
        return node, tokens
    else:
        raise ValueError(f"Token inattendu: {token}")
