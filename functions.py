''' FUNCTIONS
(1) DEFINE VS CALL
(2) Parametr vs Argument
(3) Keyword & default arguments
(4) Scope
'''

print("====== DEFINE VS CALL ======")
# built in fucntion > print() type()
# Functions - reusable block of code!
# Instead of block {} in Java, Python uses indentation


# DEFINE
def greet(a):
    print(f"How do you do, {a}")


def greeting(b):
    print("greeting is executed")
    return f"Hi {b}"


# CALL
result1 = greet("Martin")
print("result1:", result1)

result2 = greeting("Justin")
print("result2:", result2)


print("==== Keyword & de ====")
# DEFINE


def give_greet(name, age=22):
    print("give_greet is executed")
    return f"Hi {name}, you are {age} years old!"


# CALL
result3 = give_greet("Justin", 28)
print("result3:", result3)

result4 = give_greet("John",)
print("result4:", result4)


print("======== Scope =======")
b = 100                   # 3

# DEFINE


def calculate(a, b):       # 2
    c = a * b              # 1
    print(f"the c value: {c}")


# CALL
calculate(5, 50)
