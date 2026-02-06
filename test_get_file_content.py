from functions.get_file_content import *

print("Result for current directory:\n")
print(get_file_content("calculator", "main.py"))
print("\n")

print("Result for 'pkg' directory:\n")
print(get_file_content("calculator", "pkg/calculator.py"))
print("\n")

print("Result for '/bin' directory:\n")
print(get_file_content("calculator", "/bin/cat"))
print("\n")

print("Result for '../' directory:\n")
print(get_file_content("calculator", "pkg/does_not_exist.py"))
print("\n")