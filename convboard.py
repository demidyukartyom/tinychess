from tinyboard import tinyboard

# funcs to reformat to tinyboard

# probably should call it convertion to intermediate variant
# (which i should define)
# and make real compression next stage so i wouldnt refactor
# Many-To-Many variants of other formats to compressed variants


def raw(id):
    return tinyboard(id)


def FEN(id):
    id = str(id).split()
    result = 1 << 8  # to not loss next 0s

    pieces = id[0].split("/")
    for i in range(8):
        formatted = ""
        for j in range(len(pieces[i])):
            if ord(pieces[i][j]) > 48 and ord(pieces[i][j]) < 58:
                formatted += str((ord(pieces[i][j])-48)*'0')
            else:
                formatted += pieces[i][j]
        pieces[i] = formatted

    quantw = 0
    quantb = 0
    for i in range(8):
        for j in range(len(pieces[i])):
            if pieces[i][j] in ("R", "N", "B", "Q", "K", "P"):
                result <<= 3
                flag = True
                match pieces[i][j]:
                    case "R":
                        result += 0b000
                    case "N":
                        result += 0b001
                    case "B":
                        result += 0b010
                    case "Q":
                        result += 0b011
                    case "P":
                        result += 0b100
                    case "K":
                        result += 0b101
                    case _:
                        flag = False
                if flag:
                    result <<= 3
                    result += j
                    result <<= 3
                    result += 7-i
                    quantw += 1
                    result += (1 << quantw * 9 + quantb * 9 + 4)

            elif pieces[i][j] in ("r", "n", "b", "q", "k", "p"):
                result <<= 3
                flag = True
                match pieces[i][j]:
                    case "r":
                        result += 0b000
                    case "n":
                        result += 0b001
                    case "b":
                        result += 0b010
                    case "q":
                        result += 0b011
                    case "p":
                        result += 0b100
                    case "k":
                        result += 0b101
                    case _:
                        flag = False
                if flag:
                    result <<= 3
                    result += j
                    result <<= 3
                    result += 7 - i
                    quantb += 1
                    result += (1 << quantw * 9 + quantb * 9)
    result <<= 4
    if "K" in id[2]:
        result += 0b1
    if "Q" in id[2]:
        result += 0b10
    if "k" in id[2]:
        result += 0b100
    if "q" in id[2]:
        result += 0b1000

    result <<= 3
    if id[3] != "-":
        result += (bin(ord(id[3][0]) - ord('a')))

    result <<= 1
    if id[1] == "b":
        result += 0b1
    return tinyboard(result)
