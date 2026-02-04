from que2 import myclass
import time
import numpy


class myclass2:
    def __init__(self):
        self.my_class1 = ''


var_myclass1 = myclass()
var_myclass2 = myclass2()

var_myclass2.my_class1 = var_myclass1
for _ in range(10):
    time.sleep(5)
    var_myclass1.number = numpy.random.randint(10, 50)
    print('var_myclass1.number\t\t\t\t:', var_myclass1.number)
    print('var_myclass2.my_class1.number\t:', var_myclass2.my_class1.number)
    var_myclass2.my_class1.number = numpy.random.randint(10, 50)
    print('var_myclass2.my_class1.number\t:', var_myclass2.my_class1.number)
    print('var_myclass1.number\t\t\t\t:', var_myclass1.number)
