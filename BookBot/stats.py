# count every word in book


def get_num_words(book):
    content = book
    num_words = 0
    words = content.split()
    for word in words:
        num_words+=1
    return f'Found {num_words} total words'


def sort_on(items):
    return items["num"]


# count every character in book 
def get_count_char(book): 
    content = book.lower()
    characters = {}
    for chars in content:
        if chars not in characters:
            characters[chars] = 1
        else:
            characters[chars] += 1
    return characters

def sorted_characters(characters):
    char_list = []
    for chars in characters:
        get_count_char_value = characters[chars]
        char_element = {"char": chars,"num": get_count_char_value,}
        char_list.append(char_element)

    char_list.sort(reverse=True, key=sort_on)

    for item in char_list:
        if item["char"].isalpha():
            print(f"{item['char']}: {item['num']}")
    return f'============= END ==============='