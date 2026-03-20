import sys
if not len(sys.argv) == 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

def get_book_text(path):
    with open(path) as f:
        return f.read()
    
from stats import get_num_words, character_count, character_sort

def main():
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    num_words = get_num_words(text)
    num_characters = character_count(text)
    sort_characters = character_sort(num_characters)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for character in sort_characters:
        if not character["character"].isalpha():
            continue
        print(f"{character['character']}: {character['count']}")
    print("============= END ===============")

main()