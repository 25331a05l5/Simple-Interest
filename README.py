name=input("enter your name:")
p=int(input("enter principle amount:"))
r=int(input("enter rate of interest:"))
t=int(input("enter time:"))
si=(p*r*t)/100
print(name,",it is your simple intrest=",si)
print(name,",the amount paid by you:",p+si)
