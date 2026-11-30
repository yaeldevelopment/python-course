#1
students = (('Dana', 90), ('Omer', 75), ('Noa', 90))
def dict_tuple(students):
    grades={}
    for item in students:
        grades[item[0]]=item[1]
    return grades
#Dana:90
#'Dana': 90, 'Omer': 75
#'Dana': 90, 'Omer': 75, 'Noa': 90
print(dict_tuple(students))
#2
# pts={(0 ,0):"start",(2,3):"tree"}
# pts[(2,3)]="rock"
# print(pts)
# print(pts, (2, 3) in pts, (3, 2) in pts)
# print(pts[(0, 0)], pts.get((9, 9), 'empty'))
#3
# d = {'a': 1, 'b': 2, 'c': 3}
# print(list(d.items()))
# for k, v in d.items():
#  print(k, v, type((k, v)).__name__)
# print(tuple(d), tuple(d.values()))
#4
vals = (10, 20, 30)
keys = ('x', 'y', 'z')
dict=dict(zip(keys, vals))
dict['y']+=5
print(dict)
dict=tuple(dict)
print(dict)
#5
# words = ('a', 'b', 'a', 'c', 'b', 'a')
# cnt={}
# for w in words:
#     if  w in cnt:
#       cnt[w]+=1
#     else:
#        cnt[w]=1 
# print(cnt)
# best=('',0)
# for k,v in cnt.items():
#     if  v > best[1]:
#         best = (k, v)
# print(best)

#6
stock={'apple':(3,2.5),'pear':(2,4.0) }
for item,(count,price) in stock.items():
    print(item)
    print(count*price)
#stock['pear'][0] = 9#TypeError: 'tuple' object does not support item assignment