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
    print(_output)


def read_file(file: str) -> str:
    try:
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{file}'")
        _io_stream: typing.IO = open(file, "rt")
        print("---\n")
        _text: str = _io_stream.read()
        print(_text)
        print(f"\n---\nFile '{file}' closed.")
        _io_stream.close()
    except OSError as e:
        print(f"Error opening file '{file}': {e}")
    except Exception as e:
        print(e)
        print(f"\n---\nFile '{file}' closed.")
        _io_stream.close()
    return _text


def main(argc: int, argv: list[str]):
    if argc == 1:
        print(f"Usage: {argv[0]} <file>")
        return
    _text: str = read_file(argv[1])
    mutate_text(_text)


if __name__ == "__main__":
    argc = len(s.argv)    
    main(argc, s.argv)
