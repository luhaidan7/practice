print("===== number ======")
# In JAVA, variable is a name storage location
# In Python, variabe is named reference!

count = 100
count_type = type(count)
print("count:", 100)
print(f"the count: {count} and type: {count_type}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)


print("===== string ======")
# METHODS: upper() lower() find() replace()

course = "AI Python Fullstack"
result = type(course)
print(f"the result (1): {result}")

result = course.title()
print(f"the result (2): {result}")

result = course.upper()
print(f"the result (3): {result}")

result = course.replace("Fullstack", "MasterClass")
print(f"the result (3): {result}")


print("===== boolean =====")
# function > type() input() bool() int()
y = input("Give your value for y:")
print("y:", y)
result = y.isnumeric()
print(f"the input value is numeric: {result}")


# TRUTHY vs FALSE value
# TRUTHY > True 100 - 100 "MIT"
# FALSE > False 0 "" None

test_falsy = "" or False or None or 0 or 100
print("test_falsy:", bool(test_falsy))

test_truthy = "MIT"
print("the_truthy:", bool(test_falsy))
