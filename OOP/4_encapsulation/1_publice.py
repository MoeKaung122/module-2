class Salary:
    amont = 500000

    def show(self):
        print('internal show' ,self.amont)


s = Salary()
s.show()


print('ex show' , s.amont)