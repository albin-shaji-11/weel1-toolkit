def greet(name: str, excited: bool = False) -> str:
    """
    Returns a greeting message for the given name.

    Parameters:
    name (str): The name of the person to greet.
    excited (bool): If True, adds an exclamation mark to the greeting.

    Returns:
    str: A greeting message.
    """
    message = f"Hello, {name}! Welcome to AI Engineering."
    return message.upper() if excited else message


if __name__ == "__main__":
    print(greet("Albin", excited=True))


def farewell(name: str) -> str:
    """
    Returns a farewell message for the given name.

    Parameters:
    name (str): The name of the person to bid farewell.

    Returns:
    str: A farewell message.
    """
    return f"Goodbye, {name}! Keep builing."
