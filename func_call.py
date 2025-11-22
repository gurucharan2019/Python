
a = 100

def func(a):
    print(f"the value of A : {a}")
    a = 20
    print(f" the value of A changed in the function : {a}")

func(a)
print(f"the value of A after func call: {a}")
