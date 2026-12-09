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
t1=Time(20,30,40)
t2=Time(3,40,30)
t3=t1+t2
print("Sum of two times:")
t3.display()
            
    
