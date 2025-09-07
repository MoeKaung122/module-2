class Salary:
    __amont = 500000



    def show(self):
        if self.__amont < 1000000:
           print('internal show' ,self.amont)
        else:
           print('ACCC')
           




s = Salary()
s.show()


print('ex show' , s.__amont)