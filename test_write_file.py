from functions.write_files import write_file


def test():
    result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print("Result for current directory:")
    print(result)
    print("")

    result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print("Result for 'pkg/morelorem.txt' directory:")
    print(result)

    result = write_file("calculator", "/tmp/temp.txt", "this sould not be allowed")
    print("Result for '/bmp/temp.txt' directory:")
    print(result)

if __name__ == "__main__":
    test()