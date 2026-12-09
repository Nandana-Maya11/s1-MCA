class Time:
    def __init__(self ,h,m,s):
        self.__hour=h
        self.__minute=m
        self.__second=s
    def __add__(self,t):
        s=self.__second+t.__second
        m=self.__minute+t.__minute
        h=self.__hour+t.__hour
        if s>=60:
            m+=1
            s-=60
        if m>=60:
            h+=1
            m-=60
        return Time(h,m,s)
    def display(self):
        print(self.__hour,":",self.__minute,":",self.__second)
print("ENTER FIRST TIME")
h1=int(input("Hour:"))
m1=int(input("Minute:"))
s1=int(input("Second:"))
print("ENTER SECONND TIME")
h2=int(input("Hour:"))
m2=int(input("Minute:"))
s2=int(input("Second:"))
t1=Time(h1,m1,s1)
t2=Time(h2,m2,s2)
t3=t1+t2
print("Sum of two times:")
t3.display()
