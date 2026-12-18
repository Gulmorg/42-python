import sys as s
import typing


def main(argc: int, argv: list[str]):
    if argc == 1:
        print(f"Usage: {argv[0]} <file>")
        return
    try:
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{argv[1]}'")
        _io_stream: typing.IO = open(argv[1], "rt")
        print("---\n")
        _text: str = _io_stream.read()
        print(_text)
        print(f"\n---\nFile '{argv[1]}' closed.")
        _io_stream.close()
    except OSError as e:
        print(f"Error opening file '{argv[1]}': {e}")
    except Exception as e:
        print(e)
        print(f"\n---\nFile '{argv[1]}' closed.")
        _io_stream.close()


if __name__ == "__main__":
    argc = len(s.argv)    
    main(argc, s.argv)
