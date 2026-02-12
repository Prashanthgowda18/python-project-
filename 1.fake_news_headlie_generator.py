#fake news head line generator

'''list of words , 
how -> subject(who ,what),
action(decession) , 
place ,objects (where,  with what)
random module

concepts -- list, random.choice, ptint(), input(), while, f string .'''

import random

subjects = [
    'Government',
      'elon musk', 
      'virat kohli', 
      'Celebrities', 
      'Politicians'
  ]
actions = [
    'announce', 
    'discover', 
    'won the ipl trophy',
      'investigate', 
      'cancled the project'
      'ordered to arrest'
    ]
places = [
    'in india',
    'in the bangalore',
    'at india gate',
    'during the match',
    'inside the parliament'
    ''
]

while True:
    subject = random.choice(subjects)
    actions= random.choice(actions)
    place = random.choice(places)

    headlines = f"BREAKING NEWS: {subject} {actions} {place}"
    print("\n" + headlines)

    user_input = input("\n Do you want to generate another headline? (yes/no): ").strip().lower()
    if user_input == 'no':
        break
    print("\n thank you for using the fake news headline generator. Goodbye!")


