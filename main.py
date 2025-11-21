
import sys

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents

from stats import get_num_words, get_num_characters, sort_letters

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        book_path = sys.argv[1]
        text = get_book_text(book_path)
        value = get_num_words(text)
        # print(f"Found {value} total words")
        letter_count = get_num_characters(text)
        
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {book_path}...")
        print("----------- Word Count ----------")
        print(f"Found {value} total words")
        print("--------- Character Count -------")
        sorted_letters = sort_letters(letter_count)
        print("============= END ===============")

main()