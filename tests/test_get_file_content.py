from functions.get_file_content import get_file_content

result=get_file_content("examples/calculator", "lorem.txt")
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")
print(get_file_content("examples/calculator", "main.py"))
print(get_file_content("examples/calculator", "pkg/calculator.py"))
print(get_file_content("examples/calculator", "/bin/cat"))
print(get_file_content("examples/calculator", "pkg/does_not_exist.py"))