import random
subject=["Shahrukh Khan",
         "virat kholi",
         "Nirmala sitaraman",
         "A Mumbai Cat",
         "A Group of Monkeys",
         "Prime Ministed Modi",
         "Auto Rickshaw Driver from Delhi"
         ]
action=[
    "Lanuches",
    "cancles",
    "dances with",
    "eats",
    "declares war on",
    "orders",
    "celebrates"
]
places_or_things=[
    "at Red Fort",
    "in Mumbai Local Train",
    "a plate of samosa",
    "inside parliment",
    "at Ganga Ghat",
    "During IPL Match",
    "at India Get"
    ]

while True:
    sub=random.choice(subject)
    act=random.choice(action)
    places=random.choice(places_or_things)

    headline= f" BREAKING NEWS:{sub} {act} {places} "
    print("\n"+ headline)
    user_input=input("\n Do you want another headline (yes/no)").strip().lower()
    if user_input == 'no':
        break
print("\n Thanks for using the fake news headline genarator. Have a fun")