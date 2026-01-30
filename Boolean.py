print("7 or 20=", 7 or 20)#look at the first valu that will satisfy the condition true.
# the first one that satisfies is #7 because it is the first value, even though 7 and 20 are true values. Remeber only 0 is false.
#Here we use AND
print("7 and 20=", 7 and 20)
print((7-7) or 21/3 or 16)#here the answer we get is 7.0,
# not 7. We need to go from left to right, 7-7 is 0
# and false is 0 and 21/3 is the first real value.

#now we try using and
print(7 and None and 22) # it takes the first false value that breaks value.
#not just returns True or False
print(not 7)
print(not True)
print(not 0)


