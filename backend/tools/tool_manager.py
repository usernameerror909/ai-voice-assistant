from tools.calculator_tool import calculate
from tools.time_tool import get_time


def detect_tool(message):

    msg = message.lower()

    if "time" in msg:
        return "time"

    if any(op in msg for op in ["+", "-", "*", "/"]):
        return "calculator"

    return None


def use_tool(tool, message):

    if tool == "time":
        return get_time()

    if tool == "calculator":
        return calculate(message)

    return None