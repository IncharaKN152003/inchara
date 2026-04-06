class Application:

    def __init__(self,application_name,category,company,app_size,no_of_users,ratings):
        self.application_name=application_name
        self.category=category
        self.company=company
        self.app_size=app_size
        self.no_of_users=no_of_users
        self.ratings=ratings

    def signup(self):
        print(f"Signup done,{self.application_name}")

    def login(self):
     print(f"Welcome to Application!!! ,{self.application_name}")

    def logout(self):
        print("Thankyou for using")






app1=Application("Instagram","social_media","Meta",45,10000,4.4)
app2=Application("LinkedIn","Job","Microsoft",33.5,2000,4.5)
app3=Application("Whatsapp","Social media","Meta",100,3000,4.6)
app4=Application("Flipkart","E-commerce","Online_Store",52.42,4000,4.7)
app1.signup()
app1.login()
app1.logout()

app1.application_name()
app1.category()
app1.campany()
app1.app_size()
app1.no_of_users()
app1.ratings()






