preds = [("cat", 0.62), ("dog", 0.91), ("bird", 0.30), ("fish", 0.91)]
s=lambda preds:sorted(preds, key=lambda x: (-x[1], x[0]))

print(s(preds))
f=lambda preds: list(filter(lambda x:x[1]>0.6,preds))
print(f(preds))
m=lambda preds: list(map(lambda x: x[0].upper(), f(preds)))
print(m(preds))