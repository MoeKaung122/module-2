class Salary:
    _amont = 500000

    def show(self):
        print('internal show' ,self._amont)


s = Salary()
s.show()


print('ex show' , s._amont)