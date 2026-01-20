def check_inputs(word_to_find:str, char:str)->bool:
    list_of_letters = [c.lower() for c in word_to_find]
    encripted_of_letters = ["_" for c in word_to_find]
    print(encripted_of_letters)
    for i in range(len(list_of_letters)):
        if char == list_of_letters[i]:
            encripted_of_letters[i] = char
    encripted_of_letters = "".join(encripted_of_letters)
    print(encripted_of_letters)
        
    return {
        "is_present":True,
        "word":list_of_letters
            }
    
def game():
    
    pass

print(check_inputs("Word","w"))