# Create a Calulator Program
# We Have to push the Data In Online Cloud Repos - > GITHUB
def Add(A,B):
    return  A + B
def Sub(A,B):
    return  A - B
def Mul(A,B):
    return  A * B
def Div(A,B):
    try :
        return  A / B
    except ZeroDivisionError :
        print("Division by zero is Not Allowed")

# Main Body
N = int(input("Enter First Number :: "))
M = int(input("Enter Second  Number ::  "))

print(Add(N,M))
print(Sub(N,M))
print(Mul(N,M))