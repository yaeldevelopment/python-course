def call_model(prompt, temperature=0.7, max_tokens=50):
    return f"{prompt} |t={temperature}| m={max_tokens}"

result = call_model("hi")
result = call_model("hi", max_tokens=40)
result = call_model("hi", 0.9)
print(result)  