from functions.run_python_file import *

print("Result for test 1\n")
print(run_python_file("calculator", "main.py") )

print("Result for test 2\n")
print(run_python_file("calculator", "main.py", ["3 + 5"]))

print("Result for test 3\n")
print(run_python_file("calculator", "tests.py"))

print("Result for test 4\n")
print(run_python_file("calculator", "../main.py"))

print("Result for test 5\n")
print(run_python_file("calculator", "nonexistent.py"))

print("Result for test 6\n")
print(run_python_file("calculator", "lorem.txt"))
