print(f"***SIMPLE WORD COUNTER***")
print("copy the file path and paste here without ""(double quotes)")
try:
    file_name = input("Enter the file name: ")

    with open(file_name, "r") as file:
        content = file.read()

    words = content.split()
    count = len(words)

    print("Total number of words:", count)

except FileNotFoundError:
    print("Error: File not found.")
