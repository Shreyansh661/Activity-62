class employee():

    def __init__(self,name):
        self.name = name
        print(self.name)

    def __del__(self):
        print("Distructor called")
obj = employee("shreyansh")
#del obj
print("**********")