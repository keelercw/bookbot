def get_num_words(text):
    return len(text.split())

def sort_on(character):
    return character["count"]

def character_count(text):
    texts = text.lower()
    count = {}
    for character in texts:
        if character in count:
            count[character] += 1
        else:
            count[character] = 1
    return count

def character_sort(count):
    character_list = []
    for character in count:
        number = count[character]
        count_dict = {"character": character, "count": number}
        character_list.append(count_dict)
    character_list.sort(reverse=True, key=sort_on)
    return character_list

