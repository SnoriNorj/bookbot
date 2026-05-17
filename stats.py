from typing import TypedDict

class CharacterCount(TypedDict):
    char: str
    num: int

def sort_on(dict_of_char):
    return dict_of_char["num"]

def sorted_dictionary(dict_of_char):
    list_of_order = []
    for char in dict_of_char:
        list_of_order.append({"char": char,"num":dict_of_char[char]})
    list_of_order.sort(reverse=True,key=sort_on) #use sort to give order to data
    # do not quite understand the key =sort_on , and what the function is doing.
    return list_of_order

def num_string_text(text):
    words = text.split()
    return len(words)
    #we are using the split to separate the strings by whitespace,
    #unless we put a symbol into split(\n) for example
    # it automatically puts strings into a list 
    # the return is the length of the list 

def num_of_characters(text): # remember you need to have a name for the parameter. otherwise, you need to refer to file you need to use.
    dict_of_char = {}
    lowered_words = text.lower()
    for char in lowered_words: # for each string , it treating each string as a list.
        if char not in dict_of_char:
            dict_of_char[char] = 1
        else:
            dict_of_char[char] += 1
    return dict_of_char

