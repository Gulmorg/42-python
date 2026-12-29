import sys as s
import typing


def main(argc: int, argv: list[str]) -> None:
    if argc == 1:
        print(f"Usage: {argv[0]} <file>")
        return
    try:
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{argv[1]}'\n---\n")
        io_stream: typing.TextIO = open(argv[1], "rt")
    except OSError as e:
        print(f"Error opening file '{argv[1]}': {e}")
        return
    try:
        txt: str = io_stream.read()
        print(txt)
        print(f"\n---\nFile '{argv[1]}' closed.")
    except Exception as e:
        print(e)
        print(f"\n---\nFile '{argv[1]}' closed.")
    finally:
        io_stream.close()


if __name__ == "__main__":
    argc = len(s.argv)
    main(argc, s.argv)
