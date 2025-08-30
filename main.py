with open('Berlin.txt', 'w') as file:
    file.write("Hi! I'm from Berlin.")
file.close()
with open ('Belin.txt', 'r') as file:
    data = file.readlines()
    print("Words in this file are ...")
  for line in data:
    word = line.split()
    print (word) 
file.close()
