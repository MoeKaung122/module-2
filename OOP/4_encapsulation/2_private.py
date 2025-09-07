class Salary:
    __amont = 500000

    def show(self):
        print('internal show' ,self.__amont)


s = Salary()
s.show()


# print('ex show' , s.__amont)