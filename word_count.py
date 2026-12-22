import sys


def count_words_in_file(file_path: str) -> int:
    """Read a text file and return the number of words in it."""
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()
    words = text.split()
    return len(words)


def main() -> None:
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
    else:
        file_path = input("Enter the path to the text file: ").strip()

    try:
        word_count = count_words_in_file(file_path)
        print(f"The file '{file_path}' contains {word_count} words.")
    except FileNotFoundError:
        print(f"Error: File not found: {file_path}")
    except IOError as error:
        print(f"Error reading file: {error}")


if __name__ == "__main__":
    main()
