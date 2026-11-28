import sys
import typing


def print_error(message: str) -> None:
    """Print an error message on the error stream with a clear prefix."""
    sys.stdout.flush()
    print(f"[STDERR] {message}", file=sys.stderr)
    sys.stderr.flush()


def open_archive(name: str, mode: str) -> typing.IO[str] | None:
    """Open a file in the given mode. Return None (after reporting why)."""
    try:
        return open(name, mode, encoding="utf-8")
    except (OSError, ValueError) as error:
        print_error(f"Error opening file '{name}': {error}")
        return None


def read_archive(archive: typing.IO[str], name: str) -> str | None:
    """Read and close the file. Return None (after reporting why)."""
    try:
        return archive.read()
    except (OSError, ValueError) as error:
        print_error(f"Error reading file '{name}': {error}")
        return None
    finally:
        archive.close()


def write_archive(archive: typing.IO[str], name: str, data: str) -> bool:
    """Write data and close the file. Return True on success."""
    try:
        archive.write(data)
        return True
    except (OSError, ValueError) as error:
        print_error(f"Error writing file '{name}': {error}")
        return False
    finally:
        archive.close()


def transform(content: str) -> str:
    """Add the archive character '#' at the end of each line."""
    result = ""
    for line in content.splitlines():
        result += line + "#\n"
    return result


def ask_file_name() -> str:
    """Read a line from stdin without using input()."""
    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    line = sys.stdin.readline()
    if line == "":
        sys.stdout.write("\n")
        sys.stdout.flush()
    return line.strip()


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return
    name = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{name}'")
    archive = open_archive(name, "r")
    if archive is None:
        return
    content = read_archive(archive, name)
    if content is None:
        return
    print("---\n")
    print(content)
    print("---")
    print(f"File '{name}' closed.")

    new_content = transform(content)
    print("\nTransform data:")
    print("---\n")
    print(new_content)
    print("---")

    new_name = ask_file_name()
    if new_name == "":
        print("Not saving data.")
        return
    print(f"Saving data to '{new_name}'")
    target = open_archive(new_name, "w")
    if target is None:
        print("Data not saved.")
        return
    if write_archive(target, new_name, new_content):
        print(f"Data saved in file '{new_name}'.")
    else:
        print("Data not saved.")


if __name__ == "__main__":
    main()