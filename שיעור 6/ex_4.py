def add_message(mess,history=None):
    if history is None:
        history = []
    history.append(mess)
    return history

print(add_message("hello")) 
print(add_message("yael")) 