import sys
from stats import get_num_words
from stats import count_char
from stats import list_sort

def get_book_text(file_path):
    with open(file_path) as file:
        file_contents = file.read()
    return file_contents

def check_file(sys_argv):
    if len(sys.argv) == 2:
        location = sys.argv[1]
    else: sys.exit("Usage: python3 main.py <path_to_book>")
    return location

def main():
    location = check_file(sys.argv)
    book = get_book_text(location)
    get_words = get_num_words(book)
    get_char_count = count_char(book)
    words_sort = list_sort(get_char_count)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {location}...")
    print("----------- Word Count ----------")
    print(f"Found {get_words} total words")
    print("--------- Character Count -------")
    for item in words_sort:
        print(f"{item["char"]}: {item["num"]}")
    print("============= END ===============")


main()