from functions.get_files_info import *

print("Result for current directory:\n")
print(get_files_info("calculator", "."))
print("\n")

print("Result for 'pkg' directory:\n")
print(get_files_info("calculator", "pkg"))
print("\n")

print("Result for '/bin' directory:\n")
print(get_files_info("calculator", "/bin"))
print("\n")

print("Result for '../' directory:\n")
print(get_files_info("calculator", "../"))
print("\n")