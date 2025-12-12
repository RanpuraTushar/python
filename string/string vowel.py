#check
ch = input("enter your vowel alphabet:")

if ch.lower() in ['a', 'e', 'i', 'o', 'u']:
    print(ch, "is a Vowel")
else:
    print(ch, "is a Consonant")

#count
vowels = "aeiouAEIOU"
count=0

for ch in vowels:
   if ch in vowels:
       count += 1
print(count)

