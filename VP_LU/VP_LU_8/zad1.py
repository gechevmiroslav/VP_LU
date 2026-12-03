def read_file(filename):
    try:
        file = open(filename, "r")
        content = file.read()
        file.close()
        return content

    except FileNotFoundError:
        print("File not found.")
        return ""

    except PermissionError:
        print("Permission denied.")
        return ""