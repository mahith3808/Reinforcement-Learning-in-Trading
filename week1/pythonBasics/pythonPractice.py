#PROBLEM 1
# take a numerical array as input and output sum of its elements
num = list(map(float,input("Enter the numbers : ").split()))
print(sum(num))
#PROBLEM 2
# take a numerical array as input and output maximum number
num = list(map(float,input("Enter the numbers : ").split()))
print(max(num))
# PROBLEM 3
# take a sentence as input and output the number of vowels in it
sentence = input("Enter the sentence : ")
count = 0
for i in sentence:
    i = i.lower()
    if(i=='a' or i=='e' or i=='i' or i=='o' or i=='u') :
        count+=1

print(count)
# PROBLEM 4
# take a person's name and occupation as input and output "Hi {name}, you are a/an {occupation}"
name = input("Enter your name : ")
occupation = input("Enter your occupation : ")
print(f"Hi {name}, you are a/an {occupation}")
# PROBLEM 5
# take an integer > 1 as input and output whether it is prime or nor
num = int(input("Enter an integer : "))
if(num <= 1):
    print("your number is invalid")
else :
    import math
    i = 2
    while(i<=int(math.sqrt(num))):
        if(num%i==0) :
            print("The given number is not a prime")
            break
        i+=1
    else :
        print("The given number is prime")
# PROBLEM 6
# take a string and print yes if it is a palindrome(GOOGLE THIS) or no otherwise
string = input("Enter the string : ")
string=string.lower()

for i in string :
    if('a'<=i<='z') :
        continue
    else :
        string = string.replace(i,'')

for i in range(int(len(string)/2)) :
    if(string[i]!=string[len(string)-1-i]) :
        print("The given string is not a Palindrome")
        break
else :
    print("The string is a Palindrome")