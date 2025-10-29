def matchwords(words):
    ctr=0
    el=[]
    for word in words:
        if len(word)> 1 and word [0] == word[-1]:
            ctr+=1
            el.append(word)
    print("list of words with same first and last letter",el)
    return ctr
count=matchwords(["apple","aba","xyz","heh"])
print("Number of words having the same first and last letter:", count)