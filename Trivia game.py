score = 0
correct = 0

#q1 = input("what is he capital of france\n").lower()
#if q1 == "paris" or q1 == "Paris":
#    score = score + 2
#    correct = correct + 1
#else:
#    if score > 0:
#        score = score - 1









q1 = input("what is he capital of france\n").lower()
if  q1 == "paris" or q1 == "Paris":
      score = score + 2
      correct = correct + 1
      print(f"Your score is {score}")
else:

  if score > 0:
          score = score - 1
          print(f"Your score has went down by {score} points")




q1 = input("whats the capital of the US\n").lower()
if  q1 == "Washington" or q1 == "Washington dc" or q1 == "Washington DC" or q1 == "Washington Dc" or q1 == "DC" or q1 == "Washington" or q1 == "Washington"  or q1 == "dc" or q1 == "Dc":
      score = score + 2
      correct = correct + 1
      print(f"Your score is {score}")
else:s

  if score > 0:
          score = score - 1
          print(f"Your score has went down by {score} point")













print(score, correct)




