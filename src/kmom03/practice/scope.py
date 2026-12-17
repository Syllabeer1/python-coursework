x = "global"

def foo():
    global x
    x = x * 2
    print("x inside:", x)

foo()
print("x outside:", x)
# skriver ut:
# x inside: globalglobal
# x outside: globalglobal 

"""
Inbyggda scopes

"""

def outer():
    x = "local"

    def inner():
        nonlocal x
        x = "nolocal"
        print("x inner:", x)

    inner()
    print("x outer:", x)

outer()
# skriver ut:
# x inner: nonlocal
# x outer: nonlocal