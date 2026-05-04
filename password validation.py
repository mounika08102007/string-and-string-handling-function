
p=input("Enter your password:")
dig=0
lo=0
upp=0
spl=0
space=0
length=0
if len(p)>=8 and len(p)<=15 :
    lenght=1
for ch in p :
    if ch.isdigit():
        dig=1
    if ch.islower():
        low=1
    if ch.isupper():
        upp=1
    if ch.isalnum ==0 and ch.isspace():
        spl=1
    if ch.isspace():
        space =0
if length and dig and low and upp and spl and space :
        print("Valid password")
else :
        print("Invalid password")
