import os

def list_directory(path="."):
    """
    Print all files and directories in the given path.
    Default path is the current working directory.
    """
    try:
        entries = os.listdir(path)
        print(f"Contents of directory '{path}':")
        for name in entries:
            print(name)
    except FileNotFoundError:
        print(f"Error: Directory '{path}' not found.")
    except PermissionError:
        print(f"Error: Permission denied to access '{path}'.")
    except OSError as e:
        print(f"Error accessing '{path}': {e}")

if __name__ == "__main__":
    # To list current dir, leave blank or pass "."
    # To list another directory, pass its path as an argument
    import sys
    dir_path = sys.argv[1] if len(sys.argv) > 1 else "."
    list_directory(dir_path)

