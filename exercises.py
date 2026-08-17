import random  # للسؤال الأخير


# # 0
# def print_greeting():
#     python_is_fun = True
#     if python_is_fun is True:
#         print("Python is fun!")
# print_greeting()
# #1
# def check_letter():
#     hi = input("enter a letter: ")
#     if hi.lower() in "aeoiu":
#         print(f"The letter {hi} is a vowel")
#     elif hi.lower() in "qwrtypsdfghjklzxcvbnm":
#         print(f"The letter {hi} is a consonant")
#     else:
#         print("wrong input, write a latter")
#         check_letter()
# check_letter()
# #2
# def check_voting_eligibility():
#     hi = input("Please enter your age: ")
#     try:
#         hi = int(hi)
#         if hi < 0 :
#           print("dont write a negative number")
#           check_voting_eligibility()
#         elif hi < 18 :
#           print("not eligible")
#         else:
#           print("eligible")
#     except:
#         print("not a number, try again")
#         check_voting_eligibility()
# check_voting_eligibility()
# #3
# def calculate_dog_years():
#     hi = input("Please enter your age: ")
#     try:
#         hi = int(hi)
#         age = 0
#         if hi < 0 :
#           print("dont write a negative number")
#           calculate_dog_years()
#         elif hi<=2 :
#             age += hi*10
#         else :
#             age += hi*7+6
#         print(f"The dog's age in dog years is {age}")
#     except:
#         print("not a number, try again")
#         calculate_dog_years()
# calculate_dog_years()
# #4
# def weather_advice():
#     cold = input("it is cold (yes/no): ").strip().split(" ")
#     raining = input("it is raining (yes/no): ").strip().split(" ")
#     cold = "".join(cold)
#     raining = "".join(raining)
#     possiple = ["yes", "no"]
#     if cold.lower() in possiple or raining.lower() in possiple :
#         if cold == raining :
#             if cold == possiple[0] :
#                 print("Wear a waterproof coat")
#             else:
#                 print("Wear light clothing")
#         else:
#             if cold == possiple[0] :
#                 print("Wear a warm coat")
#             else:
#                 print("Carry an umbrella")
#     else :
#         print("write yes or no only")
#         weather_advice()
# weather_advice()
# # 5
# def determine_season():
#     months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
#     user_month = input(f"Enter the month of the year ({" - ".join(months)}): ").lower().strip().split(" ")
#     user_month = "".join(user_month).capitalize()
#     user_day = input("Enter the day (1-31 (if possible)): ")
#     try:
#         user_day = int(user_day)
#         if user_month in months:
#             if user_day > 31 :
#                 print("All months has at most 31 day")
#                 determine_season()
#             elif user_day > 29 and user_month == "Feb" :
#                 print("Feb has at most 29 day")
#                 determine_season()
#             elif user_day > 30 and user_month in ["Apr", "Jun", "Sep", "Nov"] :
#                 print("Apr, Jun, Sep and Nov have 30 day at most")
#                 determine_season()
#             else:
#                 season = ""
#                 if (user_month == "Mar" and user_day >= 20) or (user_month in ["Apr", "May"]) or (user_month == "Jun" and user_day <= 20):
#                     season = "Spring"
#                 elif (user_month == "Jun" and user_day >= 21) or (user_month in ["Jul", "Aug"]) or (user_month == "Sep" and user_day <= 21):
#                     season = "Summer"
#                 elif (user_month == "Sep" and user_day >= 22) or (user_month in ["Oct", "Nov"]) or (user_month == "Dec" and user_day <= 20):
#                     season = "Fall"
#                 elif (user_month == "Dec" and user_day >= 21) or (user_month in ["Jan", "Feb"]) or (user_month == "Dec" and user_day <= 20):
#                     season = "Winter"
#                 else:
#                     print("there is some thing wrong")
#                 print(f"{user_day}-{user_month} is in {season}")
#         else:
#             print("write a valid month")
#             determine_season()
#     except:
#         print("write a number in the day")
#         determine_season()
# determine_season()
# 6
def guess_number():
    real_number = random.randint(1, 100)
    try:
        for i in range(0, 5):
            if i == 0:
                user_guess = input(
                    "Enter a guess from 1 to 100, you will have 5 times to gurss the number, this is the first! \n"
                )
            elif i != 4:
                user_guess = input(f"Enter a guess from 1 to 100, this is #{i+1}\n")
            else:
                user_guess = input(f"Enter a guess from 1 to 100, this the last choice \n")
            user_guess = int(user_guess)
            if user_guess == real_number:
                print(f"great, you find it, its {real_number}")
                break
            else:
                if user_guess > 100 or user_guess < 0:
                    print("wrong range value")
                elif user_guess - real_number <= 10 and user_guess - real_number > 0:
                    if user_guess - real_number <= 5:
                        print("soo close, decrease it little bit")
                    else:
                        print("higher then expected")
                elif user_guess - real_number >= -10 and user_guess - real_number < 0:
                    if user_guess - real_number >= -5:
                        print("soo close, increase it little bit")
                    else:
                        print("lower then expected")
                elif user_guess - real_number > 0:
                    print("go lower")
                else:
                    print("go higher")
        print("you lose")     
    except:
        print("Enter a number. the game will reload.")
        guess_number()
guess_number()