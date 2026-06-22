message=input("enter your message :")
reversed=""
for char in message:
    reversed=char+reversed
print("the original message",message)
print("the reversed message is",reversed)

