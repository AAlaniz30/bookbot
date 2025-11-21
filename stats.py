def get_num_words(text):
    number = len(str.split(text))
    return number

def get_num_characters(text):
    lower_text = text.lower()

    ch_dict = {}
    
    for ch in lower_text:
        if ch in ch_dict:
            ch_dict[ch] +=1
        else:
            ch_dict[ch] = 1
    return ch_dict

def sort_letters(letter_count):
    sorted_letters = sorted(letter_count.items(), key=lambda x:x[1], reverse=True)
    for letter, count in sorted_letters:
        print(f"{letter}: {count}")



