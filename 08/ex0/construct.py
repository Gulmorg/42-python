import sys
from site import getsitepackages


def main() -> None:
    is_venv: bool = sys.prefix != sys.base_prefix
    if not is_venv:
        print("MATRIX STATUS: You are still plugged in.\n")

        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected.\n")

        print("To enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("matrix_env\\Scripts\\activate # On Windows\n")

        print("Then run this program again.")
    else:
        print("MATRIX STATUS: Welcome to the construct\n")

        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: \
{sys.prefix.split('/')[len(sys.prefix.split('/')) - 1]}")
        print(f"Environment Path: {sys.prefix}\n")

        print("SUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting the global system.")

        print("\nPackage installation path:")
        for item in getsitepackages():
            print(item)


if __name__ == "__main__":
    main()
