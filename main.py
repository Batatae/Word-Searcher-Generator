import random as rnd
import string as stg

def addWord(addtion, mold):
    word = addtion[0]
    position = addtion[1]
    walk = addtion[2]
    newmold = mold

    wordsize = len(word)
    movel = position[0]
    movec = position[1]
    for i in range(wordsize):
        newmold[movel][movec] = word[i]
        movel += walk[0]
        movec += walk[1]
    return newmold
    #[word, position, walk], mold


def checkWord(word, position, walk, mold, size):
    addit = True

    wordsize = len(word)
    movel = position[0]
    movec = position[1]

    for i in range(wordsize):
        if 0 <= movel < size and 0 <= movec < size:
            if mold[movel][movec] == '?' or mold[movel][movec] == word[i]:
                movel += walk[0]
                movec += walk[1]

            else:
                addit = False
                break
        else:
            addit = False
            break
        
    if addit == True:
        return ["addit", word, position, walk]
    
    if addit == False:
        return ["fail", position]
    

def chooseDirection(failsdirec): 
    walk = {
        "d"      :(0, +1),
        "e"     :(0, -1),
        "b"        :(+1, 0),
        "c"         :(-1, 0),
        "dbd"    :(+1, +1),
        #diag baixo direita
        "dce"      :(-1, -1),
        #diag cima esquerda
        "dbe" : (+1, -1),
        #diag baixo esquerda
        "dcd" : (-1, +1)
        #diag cima direita
    }

    again = True
    keys = [i for i in walk.keys()]

    while again:
        direction = rnd.choice(keys)
        if walk[direction] not in failsdirec:
            again = False
        elif len(walk) == len(failsdirec):
            return None

    return walk[direction]

def choosePosition(size, fails):
    Again = True
    i = 0
    while Again and i <= 50:
        position = (rnd.randint(0, size-1),rnd.randint(0, size-1))
        if position not in fails:
            Again = False
        i += 1
    return position if i<=50 else None

def showmold(mold):
    #aham
    show = ''
    for line in mold:
        show += " ".join(line)
        show += '\n'

    return show

def randomize (mold, size):
    newmold = mold
    randomletters = [i for i in stg.ascii_uppercase]

    for i in range(size):
        for j in range(size):
            if newmold[i][j] == '?':
                newmold[i][j] = rnd.choice(randomletters)
    
    return newmold

def main():
    size = int(input("Escreva o Tamanho: "))
    #input words
    #recommend ammount of words
    ogwords = ["Pato", "Miado", "amar"]
    ogwords = [i.upper() for i in ogwords]
    mold = [["?" for i in range(size)] for i in range(size)]
    words = [i for i in ogwords]

    while True:
        Redo = False
        for word in ogwords:
            fails = []
            failsdirec = []
            walk = chooseDirection(failsdirec)
            start_position = choosePosition(size, fails)
            dowhat = checkWord(word, start_position, walk, mold, size)

            if dowhat[0] == "fail":
                i = 0
                while i < 50 and dowhat[0] == "fail":
                    fails.append(dowhat[1])
                    start_position = choosePosition(size, fails)
                    if start_position is None:
                        failsdirec.append(walk)
                        walk = chooseDirection(failsdirec)
                        if walk is None:
                            mold = [["?" for i in range(size)] for i in range(size)]
                            words = [i.upper() for i in ogwords]
                            fails = []
                            failsdirec = []
                            Redo = True
                            break
                        fails = []
                        start_position = choosePosition(size, fails)
                    dowhat = checkWord(word, start_position, walk, mold, size)
                    i+=1
                if Redo:
                    break

            if dowhat[0] == "addit":
                dowhat.pop(0)
                try:
                    words.remove(word)
                except ValueError:
                    words.pop(0)
                addthis = dowhat
                mold = addWord(addthis, mold)
        if len(words) < 1:
            break

    mold = randomize(mold, size)
    return showmold(mold)

print(main())
        