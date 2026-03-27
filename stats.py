def word_count(text):
    text_list = text.split()
    return f"Found {len(text_list)} total words"

def letter_count(text):
    text_list = text.lower()
    letter_counter = {}
    for letter in text_list:
        if letter == " ":
            pass
        elif letter not in letter_counter:
            letter_counter[letter] = 1
        else:
            letter_counter[letter] += 1
    return letter_counter

def sort_on(items):
    return items["num"]

def letter_stats(letters_dict):
    letters_stat_list = []
    for letter, count in letters_dict.items():
        dict_to_append = {"char": letter, "num": count}
        letters_stat_list.append(dict_to_append)
    letters_stat_list.sort(reverse=True, key=sort_on)
    return letters_stat_list

