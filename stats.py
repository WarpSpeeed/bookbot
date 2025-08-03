def count_words(text):
    word_count = len(text.split())
    #message = f"{word_count} words found in the document"

    return word_count

def sort_on(items):
    return items["num"]

def count_chars(text):
    chars_dict = {
        'a' : 0,
        'b' : 0,
        'c' : 0,
        'd' : 0,
        'e' : 0,
        'f' : 0,
        'g' : 0,
        'h' : 0,
        'i' : 0,
        'j' : 0,
        'k' : 0,
        'l' : 0,
        'm' : 0,       
        'n' : 0,
        'o' : 0,
        'p' : 0,
        'q' : 0,
        'r' : 0,
        's' : 0,
        't' : 0,
        'u' : 0,
        'v' : 0,
        'w' : 0,
        'x' : 0,
        'y' : 0,
        'z' : 0
    }

    for char in text.lower():
        if char in chars_dict.keys():
            chars_dict[char] += 1
        else:
            continue
            
    return chars_dict

def make_list(chars_dict):
    chars_lst = []
    for char in chars_dict:
        new_dict = {}
        new_dict["char"] = char
        new_dict["num"] = chars_dict[char]
        chars_lst.append(new_dict)

    chars_lst.sort(reverse=True, key=sort_on)

    return chars_lst    
