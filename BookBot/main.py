import sys
from stats import get_num_words, get_count_char,sorted_characters,sort_on
num_worlds = None
count_char = None

#get the book from a directory and return as a string value
def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file = f.read()
    return f'{file}'

def main():
    if len(sys.argv) == 2:
        path_to_file = sys.argv[1]
        book = get_book_text(path_to_file)
        num_words = get_num_words(book)
        count_char = get_count_char(book)
        print('============ BOOKBOT ============')
        print('Analyzing book found at ' + path_to_file)
        print('----------- Word Count ----------')
        print(num_words)
        print('--------- Character Count -------')
        print(sorted_characters(count_char))
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)


main()