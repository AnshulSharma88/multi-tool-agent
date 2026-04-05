from langchain.tools import tool


@tool
def calculator(expression: str) -> str:
    """
    Evaluates a mathematical expression.
    Input should be a valid Python math expression like '25 * 48 + 100'.
    """
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Error evaluating expression: {e}"


@tool
def greet_user(name: str) -> str:
    """
    Greets a user by their name.
    Input should be the name of the user as a string.
    """
    return f"Hello, {name}! Welcome. How can I assist you today?"


@tool
def word_counter(text: str) -> str:
    """
    Counts the number of words in a given text.
    Input should be a plain text string.
    """
    count = len(text.split())
    return f"The text contains {count} words."