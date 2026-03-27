import sys
from stats import word_count, letter_count, letter_stats
def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
        return file_contents


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    content = get_book_text(sys.argv[1])
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}")
    print("----------- Word Count ----------")
    print(word_count(content))
    letters_dict = letter_count(content)
    letter_stats_list = letter_stats(letters_dict)
    print("--------- Character Count -------")
    for item in letter_stats_list:
        print(f"{item["char"]}: {item["num"]}")
main()