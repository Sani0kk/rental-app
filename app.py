def greet(name):
    return f"Вітаю, {name}! Раді бачити знову!"


if __name__ == "__main__":
    print(greet("World"))


def login(user, password):
    return user == "admin" and password == "secret"


def signup(user, password):
    return len(password) >= 8


def logout(user):
    return user + " вийшов"
