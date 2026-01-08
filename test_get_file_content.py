from functions.get_file_content import get_file_content

print("calculator/lorem.txt length:\n")
lorem_text = get_file_content("calculator", "lorem.txt")
print(len(lorem_text))
print("\n----------------------------\n")
print("calculator/lorem.txt truncation message:\n")
truncation_message_index = lorem_text.rfind("[...")
print(lorem_text[truncation_message_index:])

print("\n----------------------------\n")

print("calculator/main.py contents:\n")
print(get_file_content("calculator", "main.py"))

print("\n----------------------------\n")

print("calculator/pkg/calculator.py contents:\n")
print(get_file_content("calculator", "pkg/calculator.py"))

print("\n----------------------------\n")

print("calculator/bin/cat contents:\n")
print(get_file_content("calculator", "/bin/cat"))

print("\n----------------------------\n")

print("calculator/pkg/does_not_exist.py contents:\n")
print(get_file_content("calculator", "pkg/does_not_exist.py"))
