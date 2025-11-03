import sys
from stats import num_words, count_characters, sorted_dicts_by_value


def get_book_text():
    with open(sys.argv[1]) as f:
        file_contents = f.read()
    return str(file_contents)


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_text = get_book_text()
    print("========== BOOKBOT ===========")
    print(f"Analyzing book: {sys.argv[1]}...")
    print("--------------- Word Count ----------------")  
    print(f"Found {num_words(book_text)} total words")
    
    
    print("---------- Character Count ----------")
    
    
    char_count = count_characters(book_text)
    sorted_dict_list = sorted_dicts_by_value(char_count)

    for i in sorted_dict_list:
        print(f"{i['char']}: {i['num']}")
    print("================= END ==================")

if __name__ == "__main__":
    main()
   

