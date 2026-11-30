def greet(name):
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(greet("World"))


def login(user, password):
    return user == "admin" and password == "secret"
