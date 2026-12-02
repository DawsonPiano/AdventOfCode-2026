# hey lol, i commented out a lot of test code i used to debug
# i pride myself with this code cuz of how minimally i used AI, used it only for syntax rules mainly and then for hints twice
# this took me about 4-5hours to code, fun time really (i really dont know much about algorithms or coding)

string = "gogggvgoygogooooygggvyvrovogrovgyooyyrgggovogvogroryvorrgorrovvogvgogvroygoygvvovvgvroygoyrgvovvgoovyyrrroyvovvogrgvoorgggoovoyvvoogggrvroogyryygyyrogroorgogrgvyrvooyvvoggvgoygroogrovrgygggoygovgvvyrvvvovovorgggooorgvvgrrgyvgyoyogvgoyyovgoyrvvogvyvovoovoogrvggoggoooyoorgorrgrrvyrvyyggorggoogyrgyoovrgrgogorgyoovvrrovooorrovvorrryrvvorryrvgggvogrorrvoroggovvggoovovgoygvgrvgooorvvooooyyoogvroyrgorggrggogyygogggggyrogygrvgrooovoooorvoyrovvgygororvvvvrovroygyogryoogyyogogvygyororrgvgrggorgggvvvogrygrroyvoorovrovvgorgvygrvvovoyvovggyovoygggovrooygggovggogvrgvgrooogooooyoovrrgggggoogvyorvorvgggggyroryogrrgryoyvrgvgorgogoogovyvvyggvgrgroyrvgggogovvvovgrvvgooogggyvrggyrovvggrvvgggrrrvgvgoorvgogvryrvorvrvgoyoogoovgvgyygggyvgvyggoogrvoogovoyryvvvvgvrogovyovorrorgggyvvvvvgyvgvrgyvggvyggrogogrogoyrogoogoyoyovygoggvrgogovoggyyrgogggrggvoorvyooogyorooggrvyyogryggogrovvgvyvgyooovggrgyrrgovvgyroovyovggvyygggrgvrrggvvyggvvoovvvrovyvvgvovogrgvgvogoyrvovvogovgyvroorvgyovoyvgoooorgogrooyg"
first = [('r','o'),('r','y'),('r','g'),('r','b'),('r','v'),('r','r')]
one = [('r','o'),('o','y'),('y','g'),('g','b'),('b','v'),('v','r')]
two = [('r','y'),('o','g'),('y','b'),('g','v'),('b','r'),('v','o')]
three = [('r','g'),('o','b'),('y','v'),('g','r'),('b','o'),('v','y')]
four = [('r','b'),('o','v'),('y','r'),('g','o'),('b','y'),('v','g')]
five = [('r','v'),('o','r'),('y','o'),('g','y'),('b','g'),('v','b')]
six = [('r','r'),('o','o'),('y','y'),('g','g'),('b','b'),('v','v')]

s2='oroygbvroroygbvr' #11
s3='vbgyor' #30
s4='vvvvvv' #35
s6 = "vrvbvg"

arranged = "rvbgyo"

def bsort(s): # struggled a hell lot to sort it manually, then i remembered the syntax for bubblesort and it was easy goign from there
    s = list(s)
    r = 'r'
    for i in range((len(s))):
        for j in range(len(s)-1):
            if arranged.index(s[j]) > arranged.index(s[j+1]):
                temp = s[j+1]
                s[j+1] = s[j]
                s[j] = temp

    return s
# bsort(s6)

def count(s2):
    c=0
    for i in range((len(s2))):
        # print(i-1,i,end=' ',sep="")
        if i==0:
            for j in range(len(first)):
                if one[j][1]==s2[0]:
                    c+=(j+1)
                    # print(j,c)


        else:
            # print(s2[i-1],s2[i])
            match (s2[i-1],s2[i]):
                case (l,r) if (l,r) in one:
                    c+=1
                    # print("case1 was passed")
                case (l,r) if (l,r) in two:
                    c+=2
                    # print("case2 was passed")

                case (l,r) if (l,r) in three:
                    c+=3
                    # print("case3 was passed")

                case (l,r) if (l,r) in four:
                    c+=4
                    # print("case4 was passed")

                case (l,r) if (l,r) in five:
                    c+=5
                    # print("case5 was passed")

                case (l,r) if (l,r) in six:
                    c+=6
                    # print("case6 was passed")

                case _:
                    print("error")
                    break
            # print("count:",c)
    print('THE FINAL CODE:')
    print(c)
    print()

count(bsort(string))
# count(s3)
# count(s4)
