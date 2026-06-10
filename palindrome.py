##s="121"
s="Python"
rev=""

for ch in s:
    rev=ch+rev

print("Palindrome"  if s==rev  else "not palindrome")
print(rev)
