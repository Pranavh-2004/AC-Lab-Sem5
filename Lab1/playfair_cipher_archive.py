def clean(text):
    text = text.lower()
    pairwise=[]
    pairwise_text=""
    doubles = False
    for i in range(len(text)-1):
        if(text[i]==text[i+1]):
            doubles = True
            break
        else:
            continue
    
    if(doubles == False):
        if(len(text)%2==0):
            for i in range(0,len(text),2):
                pair = text[i:i+2]
                pairwise.append(pair)
        else:
            text=text+'x'
            for i in range(0,len(text),2):
                pair = text[i:i+2]
                pairwise.append(pair)

    else:
        # for i in range(len(text)):
        #     if(text[i]!=text[i+1]):
        #         pairwise.append(text[i:i+2])
        #         i+=1
        #     else:
        #         if(text[i]!='x'):
        #             pairwise.append(text[i]+'x')
        #         else:
        #             # pairwise.append(text[i]+(chr(ord(text[i])-ord('a')+1)+ord('a')))
        #             pairwise.append(text[i]+'z')

        i = 0
        while i < len(text):
            if i == len(text)-1:
                if(text[-1]!='x'):
                    pairwise.append(text[i]+'x')
                else:
                    pairwise.append(text[i]+'z')
            elif(text[i]!=text[i+1]):
                pairwise.append(text[i:i+2])
                i+=2
            else:
                if(text[-1]!='x'):
                    pairwise.append(text[i]+'x')
                else:
                    pairwise.append(text[i]+'z')
                i+=1

    pairwise_text = str(pairwise)
    return pairwise, pairwise_text

def matrix(key):
    matrix = []
    # matrix_text = ""
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    uniq_key = []

    # uniq_key = list(set(key))
    # for i in uniq_key:
    #     matrix_text+=i
    # for i in alphabet:
    #     if i not in uniq_key:
    #         matrix_text+=i

    # if('i' in uniq_key or 'j' in uniq_key):
    #     pass
    # else:
    #     for i in range(len(matrix_text),5):
    #         matrix.append(list[i:i+5])

    for i in key.lower():
        if i not in uniq_key and i.isalpha():
            uniq_key.append(i)
    
    # for i in uniq_key:
    #     matrix_text+=i

    # for i in alphabet:
    #     if i not in uniq_key:
    #         matrix_text+=i

    # if 'i' in matrix_text and 'j' in matrix_text:
    #     matrix_text = matrix_text.replace('j', '')
    # elif 'j' in matrix_text and 'i' not in matrix_text:
    #     pass

    matrix_letters = uniq_key[:]
    for i in alphabet:
        if i not in uniq_key:
            matrix_letters.append(i)

    if('i' not in uniq_key and 'j' not in uniq_key):
        i_index = matrix_letters.index('i')
        matrix_letters[i_index] = 'ij'
        matrix_letters.remove('j')
    else:
        last_pair = matrix_letters[-2:]
        matrix_letters = matrix_letters[:-2]
        matrix_letters.append(last_pair[0]+last_pair[1])

    
    for i in range(0,25,5):
        matrix.append(matrix_letters[i:i+5])
    
    return matrix

def encrypt(plaintext, key):
    pairs, _ = clean(plaintext)
    key_matrix = matrix(key)

    pos = {}
    for i in range(5):
        for j in range(5):
            cell = key_matrix[i][j]
            if len(cell) == 1:
                pos[cell] = (i,j)
            else:
                for letter in cell:
                    pos[letter] = (i,j)

    result = ""
    for pair in pairs:
        char1, char2 = pair[0], pair[1]
        row1, col1 = pos[char1]
        row2, col2 = pos[char2]

        if row1 == row2:
            new_char1 = key_matrix[row1][((col1)+1)%5]
            new_char1 = key_matrix[row2][((col2)+1)%5]
        elif col1 == col2:
            new_char1 = key_matrix[((row1)+1)%5][col1]
            new_char1 = key_matrix[((row2)+1)%5][col2]
        else:
            new_char1 = key_matrix[row1][col2]
            new_char2 = key_matrix[row2][col1]
        
        if len(new_char1) > 1:
            new_char1 = new_char1[0]
        if len(new_char2) > 1:
            new_char2 = new_char2[0]

        result+= new_char1 + new_char2
    
    return result

if __name__ == "__main__":
    plaintext = input("Enter the text to encrypt: ")
    key = input("Enter the key: ")
    ciphertext = encrypt(plaintext, key)
    print("Encrypted text: ",ciphertext)