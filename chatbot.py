name=input("Hello dost,enter your name")



print("Namaste!Welcome buddy")
print("You can ask me basic questions,Type 'bye' to exit")

responses={
    "hello":"Hii..Welcome what can I help you",
    "how are you": "I am fine and you",
    "I am sad": " Don't worry all things will be good",
    "Who are you": "I am your chatbot",
    "What is your name": "My name is Golu,and I am your chatbot"
}

def getResponseBot(userQuestion):
    userQuestion=userQuestion.lower()
    for eachkey in responses:
        if eachkey.lower() in userQuestion:
            return responses[eachkey]
    return "I am not able to tell this"
    
while True:
    userInput=input("Please ask your question")
    if 'bye' in userInput.lower():
        print("bye dost")
        break

    reply=getResponseBot(userInput) 
    print("Bot response",reply)
    

   