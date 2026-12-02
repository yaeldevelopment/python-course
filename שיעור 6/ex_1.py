#א
# def count_tokens(prompt):
#     return len(prompt.split())
# def show_tokens(prompt):
#     arr=prompt.split()
#     for w in arr:
#         print(w)
# print(count_tokens("Hello, how are you?"))  # Output: 5 
# print(show_tokens("Hello, how are you?"))
#ב
def count_tokens(prompt):
 tokens = prompt.split()
 print(len(tokens))
def count_tokens2(prompt):
 return len(prompt.split())
a = count_tokens("hello big model")
b = count_tokens2("hello big model")
print(a, b)
print(b + 1)
try:
 print(a + 1)
except TypeError:
 print("TypeError")
#a   ['hello','big','model']
#b   3
#4
#TypeError
