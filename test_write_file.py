from functions.write_file import *

print("Result for test 1\n")
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
print("\n")

print("Result for test 2\n")
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
print("\n")

print("Result for test 3\n")
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
print("\n")
