def find_anagrams(word_list):
    anagram_dict = {}
    for word in word_list:
        sorted_word = ''.join(sorted(word))
        if sorted_word in anagram_dict:
            anagram_dict[sorted_word].append(word)
        else:
            anagram_dict[sorted_word] = [word]
    return anagram_dict

def get_anagrams(word, anagram_dict):
    sorted_word = ''.join(sorted(word))
    return anagram_dict.get(sorted_word, [])

words = ["listen", "silent", "enlist", "apple", "pale", "leap"]
anagram_dict = find_anagrams(words)

word = input("Enter a word to find anagrams: ")
print(f"Anagrams of {word}: {get_anagrams(word, anagram_dict)}")
