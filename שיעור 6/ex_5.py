def batches(data,size ):
    for  i  in range(0,len(data),size):
        yield  data[i:i+size]
print(list(batches([1,2,3,4,5],3)))
 