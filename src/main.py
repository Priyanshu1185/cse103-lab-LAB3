"""A small starter program for CSE103 practice."""


def make_greeting(name: str) -> str:
    """Return a friendly greeting for the supplied name."""
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("Name cannot be empty.")
    return f"Hello, {cleaned_name}!"


if __name__ == "__main__":
    print(make_greeting("CSE103"))
