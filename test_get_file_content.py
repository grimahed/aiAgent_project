from functions.get_file_content import get_file_content

def main():

    fData = get_file_content("calculator", "main.py")
    print(fData)
    
    fData = get_file_content("calculator", "pkg/calculator.py")
    print(fData)

    fData = get_file_content("calculator", "/bin/cat")
    print(fData)

    fData = get_file_content("calculator", "pkg/does_not_exist.py")
    print(fData)

if __name__ == "__main__":
    main()