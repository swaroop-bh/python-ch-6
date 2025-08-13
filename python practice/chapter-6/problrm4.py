p1 = "hlo"
p2 = "hi"
p3 = "bby" 

message = input("enter the comment:")

if((p1 in message)or (p2 in message)or (p3 in message)):
    print("the message is spam")

else:
    print("the message is not spam")

