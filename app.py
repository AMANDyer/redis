from chat_memory import add_message,get_recent_message
if __name__=="__main__":
    user_id="Aman"

    add_message(user_id,"Hi")
    add_message(user_id,"What is your name?")
    add_message(user_id,"How are you?")


    messages=get_recent_message(user_id)

    print("Recent chat history:")
    for i in messages:
        print("-",i)

