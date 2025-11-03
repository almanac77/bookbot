def num_words(text):
    words = text.split()
    return len(words)

def isAlphabetic(text):
    for char in text:
        if not char.lower() in 'abcdefghijklmnopqrstuvwxyz':
            return False
    return True

def count_characters(text):
    lower_text = text.lower()
    char_count = {}
    for char in lower_text:
        if char.isalpha():
            if char in char_count:
                char_count[char] += 1
            else:
                char_count[char] = 1
    
    return char_count

def sorted_dicts_by_value(d):
    ldicts = [{"char": c, "num": i} for c, i in d.items()]
    sorted_ldicts = sorted(ldicts, key=lambda x: x["num"], reverse=True)
    return sorted_ldicts
       


