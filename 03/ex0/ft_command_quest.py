import sys as s

if __name__ == "__main__":
    argc: int = s.argv.__len__()

    print("=== Command Quest ===")
    print(f"Program name: {s.argv[0]}")

    if argc > 1:
        print(f"Arguments received: {argc - 1}")
    else:
        print("No arguments provided!")

    i: int = 1
    while i < argc:
        print(f"Argument {i}: {s.argv[i]}")
        i += 1
    print(f"Total arguments: {argc}")
