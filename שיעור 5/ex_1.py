#א
# def letters_count(s):

# s=input("enter s:")
# print(s.count("y") )
#ב
def count_letters(sen):
    d={}
 #מילון
    for i in sen:
        if i in d:
            d[i]+=1
        else:
            d[i]=1
    return d
print(count_letters("banana"))
# b 1
# a 1
#n 1
#a 2
#n 2
#a 3





