# =============================================
# 1) DATA: Texts and registered users
# =============================================
TEXTS = [
    """Situated about 10 miles west of Kemmerer, 
    Fossil Butte is a ruggedly impressive 
    topographic feature that rises sharply 
    some 1000 feet above Twin Creek Valley 
    to an elevation of more than 7500 feet 
    above sea level. The butte is located just 
    north of US 30N and the Union Pacific Railroad, 
    which traverse the valley.""",

    """At the base of Fossil Butte are the bright 
    red, purple, yellow and gray beds of the Wasatch 
    Formation. Eroded portions of these horizontal 
    beds slope gradually upward from the valley floor 
    and steepen abruptly. Overlying them and extending 
    to the top of the butte are the much steeper 
    buff-to-white beds of the Green River Formation, 
    which are about 300 feet thick.""",

    """The monument contains 8198 acres and protects 
    a portion of the largest deposit of freshwater fish 
    fossils in the world. The richest fossil fish deposits 
    are found in multiple limestone layers, which lie some 
    100 feet below the top of the butte. The fossils 
    represent several varieties of perch, as well as 
    other freshwater genera and herring similar to those 
    in modern oceans. """
]

# Registered users
users = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123"
}
# =============================================
# 2) LOGIN
# =============================================
username = input("username: ")
password = input("password: ")

if username not in users or users[username] != password:
    print("unregistered user, terminating the program..")
    exit()

print("---------------------------------------------")
print(f"Welcome to the app, {username}")
print(f"We have {len(TEXTS)} texts to be analyzed.")
print("---------------------------------------------")
# =============================================
# 3) TEXT SELECTION
# =============================================
choice = input(f"Enter a number btw. 1 and {len(TEXTS)} to select: ")

if not choice.isdigit():
    print("Invalid input, terminating the program..")
    exit()

choice = int(choice)

if choice < 1 or choice > len(TEXTS):
    print("Invalid choice, terminating the program..")
    exit()

selected_text = TEXTS[choice - 1]
# =============================================
# 4) TEXT ANALYSIS
# =============================================
# Clean and split text
words = selected_text.split()
clean_words = [word.strip(".,!?;:\"") for word in words]

word_count = len(clean_words)
titlecase_count = sum(1 for w in clean_words if w.istitle())
uppercase_count = sum(1 for w in clean_words if w.isupper() and w.isalpha())
lowercase_count = sum(1 for w in clean_words if w.islower())
numeric_count = sum(1 for w in clean_words if w.isdigit())
numeric_sum = sum(int(w) for w in clean_words if w.isdigit())

print(f"There are {word_count} words in the selected text.")
print(f"There are {titlecase_count} titlecase words.")
print(f"There are {uppercase_count} uppercase words.")
print(f"There are {lowercase_count} lowercase words.")
print(f"There are {numeric_count} numeric strings.")
print(f"The sum of all numbers is {numeric_sum}.")
# =============================================
# 5) WORD LENGTH GRAPH
# =============================================
lengths = {}
for w in clean_words:
    lengths[len(w)] = lengths.get(len(w), 0) + 1

print("---------------------------------------------")
print("LEN|  OCCURRENCES  |NR.")
print("---------------------------------------------")

for length in sorted(lengths):
    count = lengths[length]
    print(f"{length:>3}|{'*' * count:<15}|{count}")