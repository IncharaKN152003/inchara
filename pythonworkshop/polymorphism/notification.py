class Notify:

    def get_notify(self):
        pass

class Insta(Notify):

    def get_notify(self):
        print("Notify me from Insta!!!")

class FB:
    def get_notify(self):
        print("Notify me from FB!!!")

insta1=Insta()
insta1.get_notify()

fb=FB()
fb.get_notify()



