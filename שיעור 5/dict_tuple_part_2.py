#7
# prompt=('the','cat ','sat','on' , 'mat', 'the')
# vocab=set(prompt)
# print(len(prompt), len(vocab), sorted(vocab))
# vocab.add('dog')
# vocab.add('cat')
# vocab.discard('zzz')
# vocab.remove('on')
# print(len(vocab), sorted(vocab), 'cat' in vocab, 'on' in vocab)
# try:
#  vocab.remove('on')
# except KeyError as e:
#   print('KeyError', e)
#8
# test={5,6,7,8}
# train={1,2,3,4,5,6}
# print(sorted(test & train),sorted(test | train))
# print(sorted(train - test),sorted(test - train),sorted(test ^ train))
# print(len(train & test) > 0, {1, 2} <= train, train.isdisjoint({9}))
#9
# stop = {'the', 'a', 'on'}
# docs = {
# 'd1': ('the', 'cat', 'sat', 'on', 'the', 'mat'),
# 'd2': ('a', 'dog', 'sat', 'on', 'the', 'rug'),
# 'd3': ('stocks', 'fell', 'on', 'monday'),
# }
# query = ('cat', 'sat', 'mat')
# set_query=set(query)
# set_query.difference_update(stop)

# for (doc,words) in docs.items():
#  set_words=set(words)
#  set_words.difference_update(stop)
#  docs[doc]=set_words
# print(docs)
# best = ('', 0.0)   
# for (doc,words) in docs.items():
#  sim= len(set_query & words) / len(set_query | words)
#  if(sim>best[1]):
#   best = (doc, sim)
# print(best)
#10
samples = (('good movie', 'pos'), ('bad plot', 'neg'), ('good movie', 'pos'),
('great cast', 'pos'), ('bad plot', 'pos'))

uniq=set(samples)
labels=set()
dict={}
for (text,lable) in sorted(uniq):
  labels.add(lable)
  if lable in dict:
    dict[lable]+=1
  else:
    dict[lable]=1
print(  labels)
print(  dict)
#ג
#labels dict
#{}       {}
#{"neg"}{"neg":1}
#{"neg","pos"}{"neg":1,"pos":2}
#{"neg","pos"}{"neg":1,"pos":3}
last = {}
conflict = set()

for text, label in sorted(uniq):
    if text in last:
       if label!=last[text]:
          conflict.add(text)
    else:
       last[text]=label
#last  conflict
#{}     {}
#{'bad plot':'neg'}{}
#{'bad plot':'neg','good movie':'pos'}{}
#{'bad plot':'neg','good movie':'pos','great cast':'pos'}{}
#{'bad plot':'neg','good movie':'pos','great cast':'pos'}{'bad plot'}
print(conflict)
cache = {}
hits = 0
calls = (('m1', 'hi'), ('m1', 'hello'), ('m1', 'hi'), ('m2', 'hi'))
for model, prompt in calls:
    key = (model, prompt)
    if key in cache:
        hits += 1
    else:
        cache[key] = 'answer ' + str(len(cache))
#cache hits
#{('m1', 'hi'):'answer 0'}0
#{('m1', 'hi'):'answer 0',('m1', 'hello'):'answer 1'}0
#{('m1', 'hi'):'answer 0',('m1', 'hello'):'answer 1'}1
#{('m1', 'hi'):'answer 0',('m1', 'hello'):'answer 1',('m2', 'hi'):2}1
print(hits)
print(cache)

