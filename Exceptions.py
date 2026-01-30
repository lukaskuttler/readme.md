prompt = "what is your name?"
name = input(prompt)
#if name == "Bob":
    #print("FU BOB")

#else:
   # print("nice to meet you,", name)

try:
    prompt2 = "how old are you," + name + "? "
    age = input(prompt2)
    #convert to int
    age = int(age)
    print("you were born in,", 2025 - age)
except ValueError:
    print("sorry,", name, "but that is not a number")
except NameError:
    print("sorry,", name, "but that is not a number")
except:
    print("all other exceptions go here!")
else:
    print("thank you for playing fare and square")
finally:
    print("this is always at the end no matter what")