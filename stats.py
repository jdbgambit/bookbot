def get_num_words(book):
    count = 0
    words = book.split()
    for word in words:
        count += 1
    return count

def count_char(book):
    char_dict = {}
    words = book.split()
    for word in words:
        for i in range(0, len(word)):
            tolower = word[i].lower()
            if tolower in char_dict:
                char_dict[tolower] += 1
            else:
                char_dict[tolower] = 1
    return char_dict

def sort_on(items):
    return items["num"]

def list_sort(dict):
    char_list = list()
    for k, v in dict.items():
        char = {}
        if (k.isalpha()):
            char["char"] = k
            char["num"] = v
            char_list.append(char)
    char_list.sort(reverse=True, key=sort_on)
    return char_list