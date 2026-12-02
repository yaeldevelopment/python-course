# tokens_total = 0
# def log_usage(n):
#     global tokens_total
#     tokens_total += n
# log_usage(20)
# print(tokens_total)

#מעקב 
total_tokens = 0
def log_usage(n):
 global total_tokens
 total_tokens = total_tokens + n
 return total_tokens
def log_usage_local(n):
 total_tokens = 100
 total_tokens = total_tokens + n
 return total_tokens
print(log_usage(5))
print(log_usage(7))
print(log_usage_local(1))
print(total_tokens)
#total_tokens=0
#5
#12
#101
#12
