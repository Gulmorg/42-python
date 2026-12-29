def secure_archive(file: str, mode: str = "r",
                   content: str = "") -> tuple[bool, str]:
    success: bool = False
    out_str: str = ""
    try:
        if mode == "r":
            with open(file, "r") as io:
                out_str = io.read()
        elif mode == "w":
            with open(file, "w") as io:
                io.write(content)
            out_str = "Content successfully written to file"
        else:
            out_str = "Invalid read/write mode, use \"r\" or \"w\""
            return (success, out_str)
        success = True
    except BaseException as e:
        out_str = str(e)
    finally:
        return (success, out_str)


def main() -> None:
    print("=== Cyber Archives Security ===\n")
    output: tuple[bool, str] = (False, "")
    print("Using 'secure_archive' to read from a nonexistent file:")
    output = secure_archive("ancient_fragment.tx")
    print(f"({output[0]}, \"{output[1]}\")\n")

    print("Using 'secure_archive' to read from an inaccessible file:")
    output = secure_archive("/etc/shadow")
    print(f"({output[0]}, \"{output[1]}\")\n")

    print("Using 'secure_archive' to read from a regular file:")
    output = secure_archive("ancient_fragment.txt")
    print(f"({output[0]}, {output[1]})\n")

    print("Using 'secure_archive' to write previous content to a new file:")
    output = secure_archive("test.txt", "w", output[1])
    print(f"({output[0]}, {output[1]})\n")

    print("Using 'secure_archive' to ab from a regular file:")
    output = secure_archive("ancient_fragment.txt", "+ab")
    print(f"({output[0]}, {output[1]})\n")

    print("Using 'secure_archive' to write previous content to a new file:")
    output = secure_archive("test.txt", "Q", output[1])
    print(f"({output[0]}, {output[1]})")


if __name__ == "__main__":
    main()
