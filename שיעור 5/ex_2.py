def sell (inv,item,qty  ):
    if(item in inv.keys() and inv[item]>qty):
        inv[item]-=qty
        return True
    else:
        return False
inv={'pear':4,'apple':10}
sell(inv, 'pear', 5)
sell(inv, 'kiwi', 1)
sell(inv, 'pear', 4)
sell(inv, 'apple', 7)
print(inv)
