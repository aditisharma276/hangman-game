print("------------WELCOME TO HANGMAN-------------\n")


print("Guess the hidden word!\n")
print("You have 5 incorrect guesses.\n")
print("Choose a category and start playing!\n")


print("Choose your category:\n")
print("1.Movies")
print("2.Technology")
print("3.Sports")
print("4.Places\n")


while True:
    n =int(input("Choose a category(1-4):"))
    if (n==1):
        category ="movies"
        break
    elif(n==2):
            category="technology"
            break
    elif(n==3):
        category="sports"
        break
    elif(n==4):
             category="places"                                                             
             break
    else:
          print("INVALID CHOICE!")    

import random
words = { 
      "movies" :{
      "threeidiots":"Three engineering students challenge the education system.",
      "ourlittlesister":"Three sisters welcome their younger half-sister.",
      "goodwillhunting":"A genius janitor discovers his potential with the help of a therapist."

},
      "technology":{
            "python":"A programming language.",
            "keyboard":"An input device.",
            "algorithm":"A step-by-step problem -solving method."
            
      },
       "sports":{
             "badminton":"A racket sport played with a shuttlecock.",
             "cricket":"A bat-and-ball game played between two teams.",
             "hockey":"A sport played with sticks and a ball."
       },
        "places":{
              "zanskar":"A remote valley in Ladakh.",
              "khimsar":"A desert village in Rajasthan.",
              "gokarna":"A beach town in Karnataka."
        }
 }

word=random.choice(list(words[category].keys()))
hint=words[category][word]
print("\nYour hint:",hint)
print("No. of letters:",len(word))
print("_"*len(word))
guesses=[]
wrong_guesses =0
max_attempts=5
stages =[
      """_ _ _ _
        |   |
        |
        |
        |
         _|_
""",

     """
     _ _ _ _
     |   |
     O
     |
     |
      
     _|_
 
""",
"""
  _ _ _ _
  |  |
  O
  |
 /|
   _|_
""",
"""_ _ _ _
  |  |
  O
  |
 /|\\
   _|_
""",
"""_ _ _ _
  |  |
  O
  |
 / \\
   _|_
""",


"""_ _ _ _
  |  |
  O
  |
 /|\\
  /
   _|_
"""

 

]


while True:
    guess=input("Guess a letter:")

    if guess in guesses:
          print("Already guessed!")
          continue
    guesses.append(guess)

    if guess in word:
          print("correct guess!")
    else:
          print("incorrect guess!")
          wrong_guesses+=1
          print(stages[wrong_guesses])
    print("Wrong attempts:",wrong_guesses)

    if all(letter in guesses for letter in word):
        print("YOU WON!")
        break
    if wrong_guesses==max_attempts:
          print("YOU LOST!")
          print("The word is:",word)
          break
print("THANKS FOR PLAYING!")



    
          
          







