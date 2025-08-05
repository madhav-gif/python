# import random

# # Subjects, actions, and places
# subjects = [
#     "Virat Kohli",
#     "BUBU",
#     "DUDU",
#     "AADU",
#     "ARBU"
# ]

# actions = [
#     "dances with",
#     "runs from",
#     "kills with a knife",
#     "eats",
#     "orders"
# ]

# places_or_things = [
#     "in Chunni",
#     "during IPL match",
#     "near Parliament",
#     "at Ganga Ghat",
#     "in Quest College"
# ]

# # Loop to generate fake headlines
# while True:
#     subject = random.choice(subjects)
#     action = random.choice(actions)
#     place = random.choice(places_or_things)

#     headline = f"BREAKING NEWS: {subject} {action} {place}"
#     print("\n" + headline)

#     user_input = input("\nDo you want another headline? (yes/no): ").strip().lower()
#     if user_input == "no":
#         break  # <-- this break is now inside the loop

# # Goodbye message after the loop ends
# print("Thanks for using the Fake News Headline Generator. Have a good day!")

#input take by users if the marks is odd than -10 and if the marks is even than +10.
# size = int(input("Enter the total number of students: "))
# marks = {}  # {"Ram": 55, "Mohan": 99, "sohan": 65}
# for i in range(size):
#     name = input("Enter the student name: ")
#     mark = int(input("Enter the student marks: "))
#     marks[name] = mark
# for name, mark in marks.items():
#     if mark % 2 == 0:
#         marks[name] = mark + 10
#     else:
#         marks[name] = mark - 10

# print("Updated marks:", marks)

# 2-you have a dictionary you can convert keys into value and values into keys.
original_dict={"a":1,"b":2,"c":7}
converted_dict={}
for key in original_dict:
    value=original_dict[key]
    converted_dict[value]=key
print(converted_dict) 

# 3-



