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
    usr_input: str = input("\n---\nEnter new file name (or empty): ")
    if usr_input == "":
        print("Not saving data.")
        return
    io_stream: typing.TextIO = open(usr_input, "w")
    print(f"Saving data to '{usr_input}'")
    io_stream.write(output)
    print(f"Data saved in file '{usr_input}'")
    io_stream.close()


def read_file(file: str) -> str:
    io_stream: typing.TextIO
    txt: str = ""
    try:
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{file}'")
        io_stream = open(file, "rt")
    except OSError as e:
        print(f"Error opening file '{file}': {e}")
        return txt
    try:
        print("---\n")
        txt = io_stream.read()
        print(txt)
        print(f"\n---\nFile '{file}' closed.\n")
        io_stream.close()
        mutate_text(txt)
    except Exception as e:
        print(e)
        print(f"\n---\nFile '{file}' closed.\n")
        io_stream.close()
    return txt


def main(argc: int, argv: list[str]):
    if argc == 1:
        print(f"Usage: {argv[0]} <file>")
        return
    read_file(argv[1])


if __name__ == "__main__":
    argc = len(s.argv)
    main(argc, s.argv)
