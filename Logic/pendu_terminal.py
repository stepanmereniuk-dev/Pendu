from file_reader import read_file

def check_if_win():
    pass

def print_HqngMan(lifes):
    match lifes:
        case 7:
            print("""
        +---+
        |   |
            |
            |
            |
            |
        =========
                  """)
        case 6:
                print("""
        +---+
        |   |
        0   |
            |
            |
            |
        =========
                  """)
        case 5:
                print("""
        +---+
        |   |
        0   |
        |   |
            |
            |
        =========
                  """)
        case 4:
                print("""
        +---+
        |   |
        0   |
        |   |
       /    | 
            |
        =========
                  """)
        case 3:
                print("""
        +---+
        |   |
        0   |
        |   |
       / \  |
            |
        =========
                  """)
        case 2:
                print("""
        +---+
        |   |
        0   |
            |
            |
            |
        =========
                  """)
        case 1:
                print("""
        +---+
        |   |
        0   |
            |
            |
            |
        =========
                  """)
                
                
    
    
    pass

def check_inputs(word_to_find:str, char:str,encripted_of_letters, life:int )->bool:
    list_of_letters = [c.lower() for c in word_to_find]
    
    is_finded = False
    for i in range(len(list_of_letters)):
        if char == list_of_letters[i]:
            encripted_of_letters[i] = char
            is_finded = True
    
    if not is_finded:
            life -= 1
            print_HqngMan(life)
            
    encripted_of_letters = "".join(encripted_of_letters)
    print(encripted_of_letters)
            
        
    return encripted_of_letters
    
def game():
    guessed_word = read_file()
    encripted_of_letters = ["_" for c in guessed_word]
    decripted_word = "".join(encripted_of_letters)
    print(decripted_word)
    lives = 7
    while  decripted_word != guessed_word and lives != 0:
        b = input("choise:___")
        check_inputs(guessed_word,b,encripted_of_letters,lives)
        
    if decripted_word != guessed_word:
        print("You win")
    else:
        print("You lose")

game()