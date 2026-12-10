from tokenizer import OPERATORS, tokenize


def infix_to_rpn(expression: str) -> list:
    """Stage 1: convert an expression string into a RPN token list."""
    # Tokenize the raw string first so numbers, parentheses, and unary minus are already normalized.
    tokens = tokenize(expression)
    # Output queue that will hold tokens in RPN order.
    output = []
    # Operator stack used to hold operators and '(' until their precedence or closing ')' resolves them.
    ops = []

    for token in tokens:
        # Numbers go straight to the RPN output because their relative order stays unchanged.
        if isinstance(token, (int, float)):
            output.append(token)

        # Opening parenthesis marks a new sub-expression boundary on the operator stack.
        elif token == "(":
            ops.append(token)

        # Closing parenthesis flushes operators back to the output until the matching '(' is found.
        elif token == ")":
            while ops and ops[-1] != "(":
                output.append(ops.pop())

            # If the stack ran out before finding '(', there was an extra ')' in the expression.
            if not ops or ops[-1] != "(":
                raise ValueError("Незбалансовані дужки.")

            # Discard the matching '(' since the sub-expression inside it is now closed.
            ops.pop()

        # Arithmetic operator: pop higher- or equal-precedence operators first so they run earlier.
        elif token in OPERATORS:
            while (
                ops
                and ops[-1] != "("
                and OPERATORS[ops[-1]] >= OPERATORS[token]
            ):
                output.append(ops.pop())

            # Push the current operator onto the stack to wait for later tokens.
            ops.append(token)

    # After reading all tokens, drain any remaining operators from the stack to the output.
    while ops:
        top = ops.pop()
        # Any leftover '(' means an opening parenthesis was never closed.
        if top == "(":
            raise ValueError("Незбалансовані дужки.")
        output.append(top)

    # Reject empty expressions or expressions that produced no valid RPN tokens.
    if not output:
        raise ValueError("Порожній або некоректний вираз.")

    return output


def evaluate_rpn(rpn_tokens: list) -> int | float:
    """Stage 2: evaluate a token list already ordered in RPN."""
    # Evaluation stack holding operands (numbers) waiting for their operator.
    stack = []

    for token in rpn_tokens:
        # Push operands onto the stack until an operator arrives.
        if isinstance(token, (int, float)):
            stack.append(token)
        else:
            # Every supported binary operator needs two operands on the stack.
            if len(stack) < 2:
                raise ValueError("Некоректний математичний вираз.")

            # Pop in reverse order: the top item is the right-hand operand 'b', then left-hand 'a'.
            b = stack.pop()
            a = stack.pop()

            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            elif token == "/":
                if b == 0:
                    raise ZeroDivisionError("Ділення на нуль.")
                stack.append(a / b)

    # A valid RPN expression reduces to exactly one final value on the stack.
    if len(stack) != 1:
        raise ValueError("Некоректний математичний вираз.")

    result = stack[0]
    # Format whole-number floats like 4.0 as clean integers (4) for console output.
    if isinstance(result, float) and result.is_integer():
        return int(result)
    return result