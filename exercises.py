# 0
def print_greeting():
    python_is_fun = True
    if python_is_fun is True:
        print("Python is fun!")
print_greeting()
#1
def check_letter():
    hi = input("enter a letter: ")
    if hi.lower() in "aeoiu":
        print(f"The letter {hi} is a vowel")
    elif hi.lower() in "qwrtypsdfghjklzxcvbnm":
        print(f"The letter {hi} is a consonant")
    else:
        print("wrong input, write a latter")
        check_letter()
check_letter()
#2
def check_voting_eligibility():
    hi = input("Please enter your age: ")
    try:
        hi = int(hi)
        if hi < 0 :
          print("dont write a negative number")
          check_voting_eligibility()
        elif hi < 18 :
          print("not eligible")
        else:
          print("eligible")
    except:
        print("not a number, try again")
        check_voting_eligibility()
check_voting_eligibility()
#3
def calculate_dog_years():
    hi = input("Please enter your age: ")
    try:
        hi = int(hi)
        age = 0
        if hi < 0 :
          print("dont write a negative number")
          calculate_dog_years()
        elif hi<=2 :
            age += hi*10
        else :
            age += hi*7+6
        print(f"The dog's age in dog years is {age}")
    except:
        print("not a number, try again")
        calculate_dog_years()
calculate_dog_years()
#4
def weather_advice():
    cold = input("it is cold (yes/no): ").strip().split(" ")
    raining = input("it is raining (yes/no): ").strip().split(" ")
    cold = "".join(cold)
    raining = "".join(raining)
    possiple = ["yes", "no"]
    if cold.lower() in possiple or raining.lower() in possiple :
        if cold == raining :
            if cold == possiple[0] :
                print("Wear a waterproof coat")
            else:
                print("Wear light clothing")
        else: 
            if cold == possiple[0] :
                print("Wear a warm coat")
            else:
                print("Carry an umbrella")
    else :
        print("write yes or no only")
        weather_advice()
weather_advice()