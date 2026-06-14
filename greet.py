def greet(name):
    """Return a greeting for the given name."""
    if not name or not name.strip():
        raise ValueError("name must be a non-empty string")
    return f"Hello, {name.strip()}!"
