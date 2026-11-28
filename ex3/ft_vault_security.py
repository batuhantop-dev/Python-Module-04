def secure_archive(
    filename: str,
    action: str = "read",
    content: str = "",
) -> tuple[bool, str]:
    """Safely read from or write to a file.

    Returns (True, file contents or success message) on success and
    (False, error message) on failure.
    """
    if action == "read":
        try:
            with open(filename, "r", encoding="utf-8") as archive:
                return (True, archive.read())
        except (OSError, ValueError) as error:
            return (False, str(error))
    if action == "write":
        try:
            with open(filename, "w", encoding="utf-8") as archive:
                archive.write(content)
            return (True, "Content successfully written to file")
        except (OSError, ValueError) as error:
            return (False, str(error))
    return (False, f"Invalid action '{action}': use 'read' or 'write'")


def main() -> None:
    print("=== Cyber Archives Security ===\n")

    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))

    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd"))

    print("\nUsing 'secure_archive' to read from a regular file:")
    success, data = secure_archive("ancient_fragment.txt")
    print((success, data))

    print("\nUsing 'secure_archive' to write previous content to a new file:")
    if success:
        print(secure_archive("new_fragment.txt", "write", data))
    else:
        print((False, "No content to write"))


if __name__ == "__main__":
    main()