class Aadhar:

    def __init__(self,name,aadhar_number,dob,finger_print,retina):
        self.name=name
        self.aadhar_number=aadhar_number
        self.dob=dob
        self._finger_print=finger_print
        self.__retina=retina

    def display_userData(self):
      print(f"Retina: {self.__retina},Aadhar_number :{self.aadhar_number}")

    def getRetina(self):
        return self.__retina


aadhar1=Aadhar("Inchara","289704195083","03/04/2003","finger","eye")
aadhar1.display_userData()
retena_aadhar1=aadhar1.getRetina()
print(retena_aadhar1)