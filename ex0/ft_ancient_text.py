import sys
import typing


def open_archive(name: str) -> typing.IO[str] | None:
    """Open a file for reading. Return None (after printing why) on failure."""
    try:
        return open(name, "r", encoding="utf-8")
    except (OSError, ValueError) as error:
        print(f"Error opening file '{name}': {error}")
        return None


def read_archive(archive: typing.IO[str], name: str) -> str | None:
    """Read and close the file. Return None (after printing why) on failure."""
    try:
        return archive.read()
    except (OSError, ValueError) as error:
        print(f"Error reading file '{name}': {error}")
        return None
    finally:
        archive.close()


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return
    name = sys.argv[1]
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{name}'")
    archive = open_archive(name)
    if archive is None:
        return
    content = read_archive(archive, name)
    if content is None:
        return
    print("---\n")
    print(content)
    print("---")
    print(f"File '{name}' closed.")


if __name__ == "__main__":
    main()