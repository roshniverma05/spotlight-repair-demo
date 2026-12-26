def parse_literal(value):
    """Parse a string containing a Python literal safely.

    Returns the corresponding Python object. Raises ValueError if the input
    is not a valid literal.
    """
    import ast
    try:
        return ast.literal_eval(value)
    except (ValueError, SyntaxError, TypeError) as e:
        raise ValueError("Only valid Python literals are accepted") from e
