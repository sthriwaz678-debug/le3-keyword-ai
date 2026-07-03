import random 
places = {
    "beach":["bali", "dhobikhola"],
    "mountains": ["everest", "annapurna"],
    "city": ["new york", "london"]

}
jokes = [
    "why did the cross the road? to get to the other side!",
    "portugal winning the world cup"
]
print("welcome to random ai")
while True:
    c = input("packing/joke/visit/exit: ").lower()
    if c == "visit":
        t = input("what type of place do you want to visit? (beach/mountains/city): ").lower()
        if t in places:
            print(f"visit",random.choice(places[t]))
        else:
            print("invalid type")
    elif c == "joke":
            print(random.choice(jokes))
    elif c == "packing":
            d = input("days:")
            print(f"pack clothes ,charger ,food,toiletpaper for {d} days")
    elif  c == "exit":
         print("goodbye")
         break
    else:
         print("invalid choice")
