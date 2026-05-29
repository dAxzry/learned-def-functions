import time

def info(name, age):
    print(f"Hello, {name}!")

    time.sleep(0.7)

    print(f"You're {age} ")

info("Dasha", 15)

time.sleep(2)

info("John", 13)