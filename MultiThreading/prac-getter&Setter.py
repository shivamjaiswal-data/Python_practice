class student :
    def __init__(self,age):
        self.__age = age

    @property

    def get_age(self):
        return self.__age

    @get_age.setter
    def get_age(self,new_age):
        if new_age > 0 :
          self.__age = new_age
        else:
            print("Invalid Age")


s1 = student(25)
print(s1.get_age)

s1.get_age = 45

print(s1.get_age)

s1.get_age = 55 
print(s1.get_age)


