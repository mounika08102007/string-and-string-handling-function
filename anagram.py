s1=input("Enter str1:")
s2=input("Enter str2:")
if len(s1)==len(s2) :
    s1=s1.lower()
    s2=s2.lower()
    if sorted(s1)==sorted(s2) :
        print("Anagram")
    else :
        print("Not Anagram")
else :
    print("Not Anagram")
