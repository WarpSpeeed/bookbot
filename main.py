import sys
from stats import count_words, count_chars, make_list

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()

    return file_contents

def make_report(sorted_char_list, path, word_count):
    if len(sys.argv) < 2:
        txt = 'Usage: python3 main.py <path_to_book>'
        sys.exit(1)
        return txt
    new_line = '\n'
    txt = '============ BOOKBOT ============' + new_line
    txt += f'Analyzing book found at {path}...' + new_line
    txt += '----------- Word Count ----------' + new_line
    txt += f'Found {word_count} total words'  + new_line
    txt += f'--------- Character Count -------' + new_line
    for item in sorted_char_list:
        txt += item['char'] + ': ' + str(item['num']) + new_line
    txt += '============= END ==============='

    return txt    
    
     
def main():
    if len(sys.argv) < 2:
        print('Usage: python3 main.py <path_to_book>')
        sys.exit(1)
    else:
        book_path = sys.argv[1]
    txt = get_book_text(book_path)
    count_msg = count_words(txt)
    count_characters = count_chars(txt)
    char_list = make_list(count_characters)
    
    report = make_report(char_list, book_path, count_msg)

    
    print(report)

main()
