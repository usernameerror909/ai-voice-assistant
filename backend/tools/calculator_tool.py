def calculate(expression):

    try:
        result = eval(expression)

        return f"The result is {result}"

    except Exception:

        return "Sorry, I couldn't calculate that."