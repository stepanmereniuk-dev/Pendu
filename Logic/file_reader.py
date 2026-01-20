import random

def read_file()->str:
    file = open("src/files/list_of_words.txt","r")
    lines = file.readlines()
    random_line = random.choice(lines)
    return random_line

    
