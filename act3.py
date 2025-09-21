import re, random
from colorama import Fore, init


init(autoreset=True)
destinations={
    "beaches":["Bali","Maldives","Phuket"],
    "mountains": ["Swiss Alps", "Rocky mountains", "Himalayas"],
    "cities":["Tokyo","Paris","New York"]
}

jokes={
    "Why don't programmers like nature? Too many bugs!",
    "Why did the computer do to the doctor? Because it had a virus!",
    "Why do travellers always feel warm? because of all their hot spots!"
}

def normalize_input(text):
    return re.sub(r"\s+"," ",text.strip().lower())
def recommend():
    print(Fore.CYAN+"TravelBot: Beaches, Mountains, Cities?")
    preference=input(Fore.YELLOW+"You: ")
    preference=normalize_input(preference)
    if preference in destinations:
        suggestion=random.choice(destinations[preference])
        print(Fore.GREEN+f"TravelBot: How about {suggestion}?")
        print(Fore.CYAN+f"TraveBot: Do you like it? (yes/no)")
        answer=input(Fore.YELLOW+"You: ").lower()
        if answer=="yes":
            print(Fore.GREEN+f"TravelBot: Awesome! Enjoy {suggestion}!")
        elif answer=="no":
           print(Fore.RED+"TravelBot: Let's try another.")
           recommend()
        else:
            print(Fore.RED+"TravelBot: I'll suggest again.")
    else:
        print(Fore.RED+"TravelBot: I don't have that type of destination")
    show_help()
def packing_tips():
    print(FOre.CYAN+"TravelBot: Where to?")
    location=normalize_input(input(Fore.YELLOW+"You: "))
    print(Fore.CYAN+"TravelBot: How many days?")
    days=input(Fore.YELLOW+"You: ")
    print(Fore.GREEN+f"TravelBot: Packing tips for {days} days in {location}:")
    print(Fore.GREEN+"- Packing versatile clothes.")
    print(Fore.GREEN+"- Bring chargers/adapters.")
    print(Fore.GREEN+"- Check weather forecast.")
def tell_joke():
    print(Fore.YELLOW+f"TravelBot: {random.choice(jokes)}")

def show_help():
    print(Fore.MAGENTA+"\nI can: ")
    print(Fore.GREEN+"- Suggest travel spots (say 'recommendation')")
    print(Fore.GREEN+"- Offer packing tips (say 'packing')")
    print(Fore.GREEN+"- Tell a joke (say 'joke')")
    print(Fore.GREEN+"Type 'exit' or 'by' to end. \n")
def chat():
    print(Fore.CYAN+"Hello! I am TravelBot")
    name=input(Fore.YELLOW+"Your name?: ")
    print(Fore.GREEN+f"Nice to meet you {name}!")
    show_help()
    while True:
        user_input=input(Fore.YELLOW+f"{name}: ")
        user_input=normalize_input(user_input)
        if "recommend" in user_input or "suggest" in user_input:
            recommend()
        elif "pack" in user_input or "packing" in user_input:
            packing_tips()
        elif "funny" in user_input or "joke" in user_input:
            tell_joke()
        elif "help" in user_input:
            show_help()
        elif "exit" in user_input or "bye" in user_input:
            print(Fore.CYAN+"TravelBot: Safe travels! Goodbye!")
            break
        else: 
            print(Fore.RED+"TravelBot: Could you rephrase?")
if __name__=="__main__":
    chat()
