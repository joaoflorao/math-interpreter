from graphviz import Digraph
import re
import os

TOKEN_SPEC = [
    ("NUMERO", r"\d+(?:\.\d+)?"),  # inteiro ou decimal
    ("PLUS", r"\+"),               # +
    ("MINUS", r"-"),               # -
    ("TIMES", r"\*"),              # *
    ("DIVIDE", r"/"),              # /
    ("POWER", r"\^"),              # ^
    ("LPAREN", r"\("),             # (
    ("RPAREN", r"\)"),             # )
    ("SPACE", r"[ \t]+"),          # ignora os espaços
]
MAP_TOKEN_OPERATOR = {
    "PLUS": "+",
    "MINUS": "-",
    "TIMES": "*",
    "DIVIDE": "/",
}

token_regex = "|".join(f"(?P<{name}>{pattern})" for name, pattern in TOKEN_SPEC)
Token = tuple[str, str]


# Recursive
class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.position = 0

    def peek(self) -> Token | tuple[(None, None)]:
        return self.tokens[self.position] if self.position < len(self.tokens) else (None, None)

    def consume(self, expected=None) -> Token:
        token = self.peek()
        if expected and token[0] != expected:
            raise SyntaxError(f"Esperado {expected}, mas o valor foi {token}")
        self.position = self.position + 1
        return token

    def parse_operation(self, parse_func, operators: tuple):
        node = parse_func()
        while True:
            token, value = self.peek()
            if token in operators:
                self.consume(token)
                node = (MAP_TOKEN_OPERATOR[token], node, parse_func())
            else:
                break
        return node

    def parse_expression(self) -> tuple:
        return self.parse_operation(self.parse_term, ("PLUS", "MINUS"))

    def parse_term(self) -> tuple:
        return self.parse_operation(self.parse_factor, ("TIMES", "DIVIDE"))

    def parse_factor(self) -> tuple:
        node = self.parse_unary()
        token, value = self.peek()
        if token == "POWER":
            self.consume(token)
            node = ("^", node, self.parse_factor())
        return node

    def parse_unary(self) -> tuple:
        token, value = self.peek()
        if token == "MINUS":
            self.consume(token)
            return "neg", self.parse_unary()
        elif token == "NUMERO":
            self.consume(token)
            return "num", float(value)
        elif token == "LPAREN":
            self.consume(token)
            node = self.parse_expression()
            self.consume("RPAREN")
            return node
        else:
            raise SyntaxError(f"Token inesperado: {token}, {value}")


def tokenize(expression: str) -> list[Token]:
    tokens = []
    for match in re.finditer(token_regex, expression):
        kind = match.lastgroup
        value = match.group()
        if kind == "SPACE":
            continue
        tokens.append((kind, value))
    return tokens


def interpret(expression: str) -> tuple:
    tokens = tokenize(expression)
    parser = Parser(tokens)
    return parser.parse_expression()


def draw_ast_tree(node, graph=None, parent=None):
    if graph is None:
        graph = Digraph()
        graph.attr('node', shape='circle')

    label = str(node[0])
    node_id = str(id(node))

    if node[0] == "num":
        label = str(node[1])
    elif node[0] == "neg":
        label = "-"

    graph.node(node_id, label)
    if parent:
        graph.edge(parent, node_id)

    # Recursão
    if node[0] in ("+", "-", "*", "/", "^"):
        draw_ast_tree(node[1], graph, node_id)
        draw_ast_tree(node[2], graph, node_id)
    elif node[0] == "neg":
        draw_ast_tree(node[1], graph, node_id)

    return graph


def calc_ast_value(node):
    if node[0] == "num":
        return node[1]
    if node[0] == "neg":
        return -calc_ast_value(node[1])
    if node[0] == "+":
        return calc_ast_value(node[1]) + calc_ast_value(node[2])
    if node[0] == "-":
        return calc_ast_value(node[1]) - calc_ast_value(node[2])
    if node[0] == "*":
        return calc_ast_value(node[1]) * calc_ast_value(node[2])
    if node[0] == "/":
        right_value = calc_ast_value(node[2])
        if right_value == 0:
            raise ZeroDivisionError(f"Erro de divisão por zero: {node}.")
        return calc_ast_value(node[1]) / right_value
    if node[0] == "^":
        return calc_ast_value(node[1]) ** calc_ast_value(node[2])
    raise ValueError(f"Nodo invalido: {node}")


if __name__ == '__main__':
    work_dir = os.getcwd()
    images_path = os.path.join(work_dir, "images")
    image_format = "png"
    filename = "ast_tree_example"

    valid_expressions = [
        "3 + 4 * 2",
        "(5 - 2) * 3",
        "2 ^ 3 ^ 2",
        "10 / 2 - 1 + 3 * 0.5",
        "2 + (3 * (4 - 1) ^ 2) / 5",
    ]
    for idx, expression in enumerate(valid_expressions, start=1):
        interpreted_expression = interpret(expression)
        ast_value = calc_ast_value(interpreted_expression)
        print(f"expressão: {expression} | resultado: {ast_value}")

        filepath = os.path.join(images_path, f"{filename}_{idx}")
        graph = draw_ast_tree(interpreted_expression)
        graph.render(filepath, format=image_format, cleanup=True)
