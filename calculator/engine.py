# The math part of the calculator.
# It reads a text like "2 + 3 * (4 - 1)" and works out the answer.
# We do NOT use eval() because eval can run any Python code, which is unsafe.

from decimal import Decimal, DivisionByZero, InvalidOperation, getcontext

getcontext().prec = 28


class CalcError(Exception):
    pass


def tokenize(text):
    # Turn "12+3.5*2" into ["12", "+", "3.5", "*", "2"]
    text = text.replace("×", "*").replace("÷", "/").replace("−", "-")
    tokens = []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch == " ":
            i += 1
        elif ch.isdigit() or ch == ".":
            start = i
            while i < len(text) and (text[i].isdigit() or text[i] == "."):
                i += 1
            number = text[start:i]
            if number.count(".") > 1 or number == ".":
                raise CalcError("Bad number")
            tokens.append(number)
        elif ch in "+-*/%()":
            tokens.append(ch)
            i += 1
        else:
            raise CalcError("Unknown symbol: " + ch)
    return tokens


class Parser:
    # Grammar (lowest priority first):
    #   expression = term (("+" | "-") term)*
    #   term       = factor (("*" | "/") factor)*
    #   factor     = ("+" | "-") factor | number "%"? | "(" expression ")"

    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def take(self):
        token = self.peek()
        self.pos += 1
        return token

    def expression(self):
        result = self.term()
        while self.peek() in ("+", "-"):
            op = self.take()
            right = self.term()
            if op == "+":
                result = result + right
            else:
                result = result - right
        return result

    def term(self):
        result = self.factor()
        while self.peek() in ("*", "/"):
            op = self.take()
            right = self.factor()
            if op == "*":
                result = result * right
            else:
                if right == 0:
                    raise CalcError("Can't divide by zero")
                result = result / right
        return result

    def factor(self):
        token = self.take()
        if token is None:
            raise CalcError("Incomplete expression")
        if token == "-":
            return -self.factor()
        if token == "+":
            return self.factor()
        if token == "(":
            value = self.expression()
            if self.take() != ")":
                raise CalcError("Missing )")
        elif token[0].isdigit() or token[0] == ".":
            value = Decimal(token)
        else:
            raise CalcError("Unexpected " + token)
        # "50%" means 0.5
        while self.peek() == "%":
            self.take()
            value = value / 100
        return value


def format_number(value):
    # Show 2.50 as 2.5 and 4.0 as 4
    if value == value.to_integral_value():
        return str(value.quantize(Decimal(1)))
    return format(value.normalize(), "f")


def calculate(text):
    tokens = tokenize(text)
    if not tokens:
        raise CalcError("Nothing to calculate")
    parser = Parser(tokens)
    try:
        result = parser.expression()
    except (InvalidOperation, DivisionByZero):
        raise CalcError("Math error")
    if parser.peek() is not None:
        raise CalcError("Unexpected " + parser.peek())
    return format_number(result)
