import sys as s
import typing


def mutate_text(text: str) -> None:
    lines: list[str] = text.split('\n')
    output: str = lines[0]
    i: int = 1
    while i < len(lines):
        output = "".join([output, "#\n", lines[i]])
        i += 1
    output = "".join([output, "#"])
    print("Transform data:\n---\n")
    print(output)
    print("\n---\nEnter new file name (or empty): ", end="")
    user_input: str = s.stdin.readline().split('\n')[0]
    if user_input == "":
        print("Not saving data.")
        return
    print(f"Saving data to {user_input}")
    io_stream: typing.TextIO = open(user_input, "w")
    print(f"Saving data to '{user_input}'")
    io_stream.write(output)
    print(f"Data saved in file '{user_input}'")
    io_stream.close()


def read_file(file: str) -> None:
    try:
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{file}'")
        io_stream: typing.TextIO = open(file, "rt")
    except OSError as e:
        s.stderr.write(f"[STDERR] Error opening file '{file}': {e}")
        return
    try:
        print("---\n")
        txt: str = io_stream.read()
        print(txt)
        print(f"\n---\nFile '{file}' closed.\n")
        io_stream.close()
        mutate_text(txt)
    except Exception as e:
        s.stderr.write(str(f"[STDERR] {e}"))


def main(argc: int, argv: list[str]) -> None:
    if argc == 1:
        print(f"Usage: {argv[0]} <file>")
        return
    read_file(argv[1])


if __name__ == "__main__":
    argc = len(s.argv)
    main(argc, s.argv)
