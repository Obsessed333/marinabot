from functions.run_python_file import run_python_file


def test():
    result = run_python_file("calculator", "main.py")
    print("Result1:")
    print(result)
    print("")

    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print("Result2:")
    print(result)

    result = run_python_file("calculator", "tests.py")
    print("Result3:")
    print(result)

    result = run_python_file("calculator", "../main.py")
    print("Result4:")
    print(result)

    result = run_python_file("calculator", "nonexistent.py")
    print("Result5:")
    print(result)

    result = run_python_file("calculator", "lorem.txt")
    print("Result6:")
    print(result)


if __name__ == "__main__":
    test()