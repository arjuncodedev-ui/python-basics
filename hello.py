def greet():
    """A function to greet the user."""
    name = "Arjun"
    message = f"Hello, {name}! Welcome to my first GitHub Project"
    print(f"\n{'*' * len(message)}")
    print(message)
    print(f"{'*' * len(message)}\n")

if __name__ == "__main__":
    greet()
