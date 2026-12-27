import sys as s
import typing


def mutate_text(text: str):
    _lines: list[str] = text.split('\n')
    _output: str = _lines[0]
    i: int = 1
    while i < len(_lines):
        _output = "".join([_output, "#\n", _lines[i]])
        i += 1
    _output = "".join([_output, "#"])
    print("Transform data:\n---\n")
    print(_output)
    print("\n---\nEnter new file name (or empty):", end="")
    _input: str = s.stdin.readline().split('\n')[0]
    if _input == "":
        print("Not saving data.")
        return
    _io: typing.IO = open(_input, "w")
    print(f"Saving data to '{_input}'")
    _io.write(_output)
    print(f"Data saved in file '{_input}'")
    _io.close()


def read_file(file: str):
    try:
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{file}'")
        _io_stream: typing.TextIO = open(file, "rt")
        print("---\n")
        _text: str = _io_stream.read()
        print(_text)
        print(f"\n---\nFile '{file}' closed.\n")
        _io_stream.close()
        mutate_text(_text)
    except OSError as e:
        s.stderr.write(f"Error opening file '{file}': {e}")
        return ""
    except Exception as e:
        print(e)
        s.stderr.write(f"\n---\nFile '{file}' closed.\n")
        _io_stream.close()


def main(argc: int, argv: list[str]):
    if argc == 1:
        print(f"Usage: {argv[0]} <file>")
        return
    read_file(argv[1])


if __name__ == "__main__":
    argc = len(s.argv)
    main(argc, s.argv)
