# Rule-Based Chat Bot

def get_response(user_data): 
    user_data = user_data.lower().strip()  

    if user_data  in ["hi", "hello", "assalam o Alaikum"]:
        return " ChatBot: Hello! how can I help you? "

    elif "who are you" in user_data:
        return "ChatBot: I am a chatbot, and you? "
    
    elif "i need your help" in user_data:
        return "ChatBot: Sure! I am here to help you.  how can I help you? "

    elif user_data in ["bye", "goodbye", "allah hafiz"]:
        return "ChatBot: okay see you tomorrow! "

    else:
        return "ChatBot: I am sorry, I don't understand what you are trying to say. "
 

def main():
    print ("\n===============Rule-Based Chat Bot===================")

    while True:
        user_data = input ("You: ")
       
        if  not user_data:
            print("ChatBot: Please enter something...")
            continue
        print(get_response(user_data))

        if user_data in ["bye", "goodbye", "allah hafiz"]:
            break

if __name__ == "__main__": # this is  main entry point of the program
    main()  



