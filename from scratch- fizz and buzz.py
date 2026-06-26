#today i will build a mini game using if else and for loop
#more than a game it is for knowledge purpose
#the name is fizz buzz game



for i in range(1,101):
    if i%3 == 0:
        print(f"{i}: Fizz")
    elif i%5==0:
        print(f"{i}: buzz")
    elif i%3==0 and i%5==0:
        print(f"{i}: FizzBuzz")