from tinyboard import tinyboard

#funcs to reformat to tinyboard

def raw(id):
    return tinyboard(id)

def FEN(id):
    id=str(id).split()
    pieces = id[0].split("/")
    quantw=0
    rankplacew=0 # zipped white pieces rank+place in format zzzxxxyyy. zzz - rank, xxxyyy - 0..7 0..7 coordinates
    quantb=0
    rankplaceb=0 # same for black pieces
    castle = 0 # 0b1 - 0-0 white castle possible, 0b10 - 0-0-0 w, 0b100, 0-0 b, 0b1000 0-0-0 b 
    take = 0 # column where el passant possible
    move = 0 # 0 - white to move, 1 - black
    #static length - move, castle, take, quant
    #dynamic - rankplaceb,rankplacew
    if id[1]=="b":
        move += 0b1

    if "K" in id[2]:
        castle+=0b1
    if "Q" in id[2]:
        castle+=0b10
    if "k" in id[2]:
        castle+=0b100
    if "q" in id[2]:
        castle+=0b1000

    if id[3]!="-":
        take+=(bin(ord(id[3][0]) - ord('a')))

    for i in range(8):
        formatted = ""
        for j in range(len(pieces[i])):
            if ord(pieces[i][j])>48 and ord(pieces[i][j])<58:
                formatted+=str((ord(pieces[i][j])-48)*'0')
            else:
                formatted+=pieces[i][j]
        pieces[i]=formatted

    # R = 000 r = 000
    # N = 001 n = 001
    # B = 010 b = 010
    # Q = 011 q = 011
    # P = 100 p = 100
    # K = 101 k = 101
    for i in range(8):
                for j in range(len(pieces[i])):
                    if pieces[i][j] in ("R","N","B","Q","K","P"):
                        if (quantw!=0):
                            rankplacew<<=3
                        flag = True
                        match pieces[i][j]:
                            case "R":
                                rankplacew+=0b000
                            case "N":
                                rankplacew+=0b001
                            case "B":
                                rankplacew+=0b010
                            case "Q":
                                rankplacew+=0b011
                            case "P":
                                rankplacew+=0b100
                            case "K":
                                rankplacew+=0b101
                            case _:
                                flag = False
                        if flag:
                            rankplacew<<=3
                            rankplacew+=j
                            rankplacew<<=3
                            rankplacew+=7-i
                            quantw+=1

                    elif pieces[i][j] in ("r","n","b","q","k","p"):
                        if (quantb!=0):
                            rankplaceb<<=3
                        flag = True
                        match pieces[i][j]:
                            case "r":
                                rankplaceb+=0b000
                            case "n":
                                rankplaceb+=0b001
                            case "b":
                                rankplaceb+=0b010
                            case "q":
                                rankplaceb+=0b011
                            case "p":
                                rankplaceb+=0b100
                            case "k":
                                rankplaceb+=0b101
                            case _:
                                flag = False
                        if flag:
                            rankplaceb<<=3
                            rankplaceb+=j
                            rankplaceb<<=3
                            rankplaceb+=7-i
                            quantb+=1

    # quant 4(w) rank+place(w) zzzxxxyyy*w;
    # quant 4(b) rank+place(b) zzzxxxyyy*b
    result = 1 << 4 # to not loss next 0s
    result = (result + quantw) << (9 * quantw)
    result = (result + rankplacew) << 4
    result = (result + quantb) << (9 * quantb)
    result = (result + rankplaceb) << 4
    result = (result + castle) << 4
    result = (result + take) << 1
    result = (result + move)
    return tinyboard(result)