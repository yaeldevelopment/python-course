node=[1,[2,3],[[4],5]]
def score_total(node):
  if isinstance(node, int):
   return node
  total = 0
  for item in node:
        total += score_total(item)

  return total

print(score_total(7))
print(score_total([1, [2, 3], [[4], 5]]))
print(score_total([]))
       