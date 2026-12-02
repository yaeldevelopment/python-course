def make_classifier(threshold):
   return lambda score:"spam" if score>=threshold else "ok"  
scores=[0.95, 0.6, 0.4]
relax=make_classifier(0.5)
strict=make_classifier(0.9)
print([relax(score) for score in scores])
print([strict(score) for score in scores])
def pipeline(text,steps):
    for step in steps:
        text=step(text)
    return text
print(pipeline("Hello WORLD",[str.strip, str.lower, lambda t: t.split(), len]))