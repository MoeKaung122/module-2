class GrandFather():
    def eye(self):
        print('eye blur')


class Father(GrandFather):
    def mouth(self):
        print('Sa Kar ma pi')

class You(Father):
    def brain(self):
        print('Nyan Yay ma Mhi')


class YouSon(You):
    def habit(self):
        print('S kyint ta sat mah ma kaung')


i = YouSon()

i.eye()
i.mouth()
i.brain()
i.habit()
