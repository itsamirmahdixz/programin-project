fasl 4
a==b    #مساوی
a !=b    #بزابز نیست
a<b    # کوچکتر از
a<=b    # کوچکتر یا مساوی
a>b     # بزرگتر از
a>=b     #  یا مساوی برگتر
a=33
b=200
if b>a:
  print("b is greater than a")
  #####################################################################################
  a=33
  b=33
  if b>a:
    print("b is greater than b")
    elif a==b:                   #کلمه کلیدی الیف میگ.ید که اگر شزایط قبلی درست نبود این شزط زا امتخان کن
      print("a and b are equal")
      #####################################################################################
      a=200
      b=33
      if b>a:
        print("b is greater than a")
        elif a==b:
          print("a and b are wqual")
          else:
            print("a is graeter than b")      #شزط اول درست نیست  و همچنین  شزط الیف درست نیست پس الس درست است
            ##################################################################################
            x=41
            if x>10:
              print("Above ten,")
              if x>20:
                print("and also above 20!")
                else:
                  print("but not above20.")        #به این حالت دستوز ایف تو در تو میگوینذ
                  ############################################################################
                  match expression:
                  case x:
                  code black
                  case y:
                  code black
                  case z:
                  code block
                  # این دستور برای انحام اقدانات مختلف بر اساس شرایط مختلف استفادخ میشود و ب جای نوشتن دستورات ایف و الس از این دستور استقاذع مبیشود
                  ##################################################################################
                  i=1
                  while i<6:
                    print(i)
                    i += 1
                    # با این حلقه میشود مجموعه ای از دستورات زا تا زمانی مه یم شرط درست یاشذ اجزا کنیم
                    ################################################################################
                    i = 1
                    while i< 6:
                      print(i)
                      if i == 3:
                        break
                        i+=1
                        #print
                        1
                        2
                        3
                        # با این دستور میتوان حلقه را حتی اگر شرط وایل درست باشذ زا متوقف کنیم
                        ##########################################################################
                        i = 0
                        while i < 6:
                          i += 1
                          if i==3:
                            continue
                            print(i)
                            # print
                            1
                            2
                            3
                            4
                            5
                            6
                            # با اچرای این دستور میتوانیم تکرار فغلی را متوقف کنیم ئ نکرار بعدی را ادامه دهیم
                            ########################################################################
                            i = 1
                            while i < 6:
                              print(i)
                              i += 1
                              else:
                                print("i is no longer less han 6")
                                #     میتووانیم یک بلوک کد را زمانی که شزط دیگر درست نباسد رت یک بار اچرا کنیم
                                ######################################################################
                                for varibale in iterable
                                # block of code

                                friuts = ["apple","bananna","cherry"]
                                for x in fruits:
                                  print(x)
                                  #print
                                  apple
                                  bananna
                                  cherry
#    حلقه فور برای اجرای و تکرار روی یک ذنباله  است
###########################################################################################################
fasl 5
def function_name (parametrs):
  return result                # دف کلید واژه برای تعریف تابع و فانکشن برای نلم تابع و پارامتر برای ورودبی های تابع و ریترن برای خروجی تابع
  #########################################################################################################
def greet() :
  print ("hello from a function")      # این کد یه  تابع به نام مای فانکشن را چاپ میکن که هنگام فراخوانی عبارت هاو فرم و فانکشن را چاپ میکند
  ########################################################################################################
    def my_function():
      print("hellofrom a function")
      my_function()    # hello form a function     برای فراخوانی یک تاابع نام ان را نوشته و به دنبال ان پرانتز قرار میدهیم
      def my_function():
        print("hello form a function")    # ما میتوانیم یک تابع را چندین بار فراخوانی کنیم
        #################################################################################################
         نام تابع از همان قوانین نام متغییر ها پیروی میکند
         نام تابع باید با یک حرف یا زیر خط شروعشود
      نام تابع  فقط میتواند شامل حروف اعداد و زیر خط باشدنام تابه به حروف کوچک و بزرگ حساس هستند
           نام های معتبر توابع :
           calculate_sum()
           _private_function()
           myfunction2()
           ###################################################################################################
           1 وقتی تابع greet() فراخوانی میشود کنترل برنامه به تعریف تابع منتقل میشود
           2 رتمام کد های تابع اجرا میشوند
           3 کنترل برنامه پس از فراخوانی تابع به دستور بعدی پرش میکند
           #################################################################################################
           دستور pass در پایتون نشان دهنده یک دستور نول است که میتواند نگهدارنده برای کد اینده باشد
           ###################################################################################################
           # function with two arguments
def add_numbers(num1, num2):
sum = num1 + num2
print("Sum: ", sum)
# function call with two values
add_numbers(5, 4)   # اینجا نام 1 و نام2 پارامتر هستد یعنی نام های متغیر که تابع انتظار دارد هنگام فراخوانی مقدار بگیرند
####################################################################################################################
def greet(name):
print("Hello", name)
# pass argument
greet("John")               # در انجا ما john را به عنوان ارگومان به تابع greet()ارسال کردیم
#####################################################################################################################
def my_function(name): # name is a parameter
print("Hello", name)
my_function("Emil") # "Emil" is an argument
# از دیدگاه یک تابع : پارامتر متغیری است که در تعریف تابع درون پرانتز ذکر شده است و ارگومان مقدار واقعی است که هنگام فراخوانی تابع به ان رسال میشود
##########################################################################################################################
def my_function(fname, lname):
print(fname + " " + lname)
my_function("Emil", "Refsnes")
# این تابع دو ارگومان را دریافت میکند و و پارامتر را نیز دریافت میکند
def my_function(fname, lname):
print(fname + " " + lname)
my_function("Emil")
# اگر سعی کنیم تابع را با تعداد ارگومان های اشتباه فراخوانی کنیم با خطا مواجه خواهیم شد
##############################################################################################################################
def my_function(name = "friend"):
print("Hello", name)
my_function("Emil")
my_function("Tobias")
my_function()
my_function("Linus")       #میتوانیم مقدار پیش فرض را به پارامتر ها اختصاصا دهیم
###############################################################################################################################
def my_function(fruits):
for fruit in fruits:
print(fruit)
my_fruits = ["apple", "banana", "cherry"]
my_function(my_fruits)
          #apple # banana # cherry
def my_function(person):
print("Name:", person["name"])
print("Age:", person["age"])
my_person = {"name": "Emil", "age": 25}
my_function(my_person)
# name : emil age : 25                 میتوانیم هر نوع داده ای را به عنوان ارگومان به یک تابع ارسال کنیم مثل رشته عدد لیست دیکشنری و...
################################################################################################################################
def greet():
# local variable
message = 'Hello'
print('Local', message)
greet()
# try to access message variable
# outside greet() function
print(message)
# وقتی متغیر هارا داخل یک تابع تعریف میکنیم این متغیر ها دامننه محلی خواهند داشت
##############################################################################################################################
# declare global variable
message = 'Hello'
def greet():
# declare local variable
print('Local', message)
greet()
print('Global', message)
# در پایتون متغییری که  خارج از تابع یا در محدوده سراسری تعریف شود به عنوان متغیر سراسریشناخته می شود
##############################################################################################################################
# outside function
def outer():
message = 'local’
# nested function
def inner():
# declare nonlocal variable
nonlocal message
message = 'nonlocal’
print("inner:", message)
inner()
print("outer:", message)
outer()
# در پایتون nonlocal کلمه کلیدی در توابع تو در تو استفاده می شودکه یک متغیر محلی داخلی نیست بلکه متعلق به دامنه یک تابع در بر گیرنده است
##################################################################################################################################
def myfunc():
x = 300
def myinnerfunc():
print(x)
myinnerfunc()
myfunc()
# 300
# متغیر ایکس در خارج تابع در دسترس نیست اما برای هر تابعی درون تابع در دسترس است
################################################################################################################################
def countdown(n):
if n <= 0:
print("Done!")
else:
print(n)
countdown(n - 1)
countdown(5)
#5 #4 #3 #2 #1 # done!
#  بازگشتی زمانی است که یک تابع خودش را فراخوانی کند
#################################################################################################################
def factorial(n):
# Base case
if n == 0 or n == 1:
return 1
# Recursive case
else:
return n * factorial(n - 1)
print(factorial(5))
#120    هر تابع بازگشتی باید دو حالت داسته باشد
# 1 حالت پایه شرطی که بازگشت را متوقف میکند
#2 یک حالت بازگشتی تابعی که خود را با یک ارگومان اصلاح شه فراخوانی میدهد
def fibonacci(n):
if n <= 1:
return n
else:
return fibonacci(n - 1) + fibonacci(n - 2)
print(fibonacci(7))                                #13
##################################################################################
name = input("Enter your name: ")
print("Hello, " + name)
# تابع اینپوت در پایتون تابعی درونی است کهمسیر تعمل با کاربر را در برنامه ها باز میکند افزودن پویایی و تعامل به کد ها یکی از مفاهیم بنیادین در برنامه نویسی است
#############################################################################################################################################
fasl 6
# کلاس : قالبی برای تعریف داده ها و رفتار های مرتبط با کلمه کلیدی class ساخته میشود
# شی : نمونه از یک کلاس با وضعیت و رفتار مشخص هر نمونه داده های مشخص خود را دارد
# ویژگی ها : اده هایمتعلق به شی معمولا دراینیت مقدار دهی میشوند
# متد ها : توابع عضو کلاس که روی وضعیت شی عمل مکیمندد و رفتار را پیاده میکنند
##################################################################################
# opp      مخفف برنامه نویسی شی گرا است
# پایتون یک زبان شی گرا است که به شما امکان میدهد کد خود را با استفاده از کللاس ها و اشیا برای سازماندهی بهتر ساختار دهید
##################################################################################################################
# هدف از شی گرایی در پایتون سخت کلاسی است که در بر گیرنده تمامی ویژگی ها و رفتار ها و متد های مرتبط با یک ماهیت باشد
##################################################################################################################
# مزایای opp        ساختار روشنی برای برنامه ها فراهم میکد
# نگهداری استفاده مجدد و اشکال زدای کد را اسان تر میکند
# به ما کمک میکند ک کدمان را ساده تر نگه داریم
# ب ما امکان میده که برنامه های قابل استفاده رابا کد کمتر بسازیم
###################################################################
# کلاس ها و اشیا دو مفهوم اصلی در برنامه نویسی شی گرا اند
#یک کلاس تعریف میکند ک یک شی گرا چگونه باید باشد و یک شی بر اساس انکلاس ایجادکندد
###############################################################################
class MyClass:
x = 5
p1 = MyClass()
print(p1.x)
# 5               تعریف یک کلاس
##############################################################################
class Person:
def __init__(self, name):
self.name = name
def greet(self):
print("Hello, my name is " + self.name)
p1 = Person("Emil")
p1.greet()
# init  این متد سازنده کانترستکتور است
# وقتی یک شی جی از کلاس ساخته میشود به طور خوکار اجرا میشود
# وظیفهاش مقار دهی اولیه به ویژگی هاست
# greet          یک متد معمولی است که باید به صورت دستی فراخوان شود و وظیفه اش چاپ یک پیام خوش امد گویی با استفاده از ویژگی نیم است
###################################################################################
class Calculator:
def add(self, a, b):
return a + b
def multiply(self, a, b):
return a * b
calc = Calculator()
print(calc.add(5, 3))
print(calc.multiply(4, 7))ئ   # ایجاد یک متد با پرامتر ها
# متد ها میتواندد درست مانند تابع معمولی پارامتر ها را بپذیرند
##########################################################
class Person:
def __init__(self, name, age):
self.name = name
self.age = age
p1 = Person("Emil", 36)
print(p1.name)
print(p1.age)
# مت اینیتسازنده ای که هنگام ساخت شی گرا اجرا میشود و ویژگی ها را مقدار دهی میکند
###########################################################
class Person:
def __init__(self, name):
self.name = name
def printname(self):
print(self.name)
p1 = Person("Tobias")
p2 = Person("Linus")
p1.printname()
p2.printname()
# کلمه سلف به خوابجت اشاره میکند که به ما امکان میدهد attribute  ها و بقیه ویژگی ها دسترسی داشته باشیم
###############################################################################
# چرا از سلف استفاده میکنیم ؟ بدون ان پایتون نمیداند که ما میخواهیم به ویژگی کداام شی دسترسی داشته باشیم
##################################################################################
class Car:
def __init__(self, brand, model):
self.brand = brand
self.model = model
car1 = Car("Toyota", "Corolla")
print(car1.brand)
print(car1.model)
# ما میتوانیم با استفاده از نقطه به ویژگی های شی دسترسی پیدا کنیم
##################################################################
class Person:
def __init__(self, name, age):
self.name = name
self.age = age
def celebrate_birthday(self):
self.age += 1
print(f"Happy birthday! You are now
{self.age}")
p1 = Person("Linus", 25)
p1.celebrate_birthday()
p1.celebrate_birthday()
#متد ها میتواندد ویژگی های یک شی را تغییر دهند با روش بالا
###################################################################
class Person:
def __init__(self, name, age):
self.name = name
self.age = age
p1 = Person("Emil", 36)
print(p1)
#
class Person:
def __init__(self, name, age):
self.name = name
self.age = age
def __str__(self):
return f"{self.name} ({self.age})"
p1 = Person("Tobias", 36)
print(p1)
# __str___               این متد یک متد ویژه است که کنترل میکند هنگام چاپ شی چه چیزی برگردانده شود
#######################################################################
class Playlist:
def __init__(self, name):
self.name = name
self.songs = []
def add_song(self, song):
self.songs.append(song)
print(f"Added: {song}")
def remove_song(self, song):
if song in self.songs:
self.songs.remove(song)
print(f"Removed: {song}")
def show_songs(self):
print(f"Playlist '{self.name}':")
for song in self.songs:
print(f"- {song}")
my_playlist = Playlist("Favorites")
my_playlist.add_song("Bohemian Rhapsody")
my_playlist.add_song("Stairway to Heaven")
my_playlist.show_songs()
# چندین متد در یک کلاس
################################################
class Person:
def __init__(self, name):
self.name = name
def greet(self):
print("Hello!")
p1 = Person("Emil")
del Person.greet
p1.greet() # This will cause an error
# میتوانیم با استاده از کلمه کلیدی del متد های یک کلاس را حذف کنیم
#############################################
وراثت
# به ما اجازه میدهد که کلاسی تعریف کنیم که تمام متد ها و ویژگی ها را ازکلاس دیگری به ارث ببریم
# کلاس والد کلاسی است که از آن ارق بری میشود و ان کلاس پایه نیز است
# کلاس فرزند کلاسی است که از کلاس دیگذری ارث بری میکند و به ان کلاس مشتق شده نیز میگویند
#######################################################
class Person:
def __init__(self, fname, lname):
self.firstname = fname
self.lastname = lname
def printname(self):
print(self.firstname, self.lastname)
#Use the Person class to create an object, and
then execute the printname method:
x = Person("John", "Doe")
x.printname()
# هر کلاس میتواند کلاس والد باشد سینتکس ان مانند ایجاد هر کلاس دیگری است
# مثال بالا یک کلاس با نام پرسون به همراه ویژگی ها فرست نیم و لست نیم و یک پرینت نیم متد ایجاد کنید
#########################################################
class Student(Person):
pass
ایجاد کلاس فرزند
# مثال بالا یک کلاس با نام استیودنت ایجاد کنید که ویژگی ها و متد های کلاس پرسون رابه ارث ببرد
x = Student("Mike", "Olsen")
x.printname()
# نکته : زمانی که از کلمه کلیدی پاس استفاده میکنیم که نمیخواهیم هیچ ویژگی یا متد دیگری به کلاس ضافه کنیم
###########################################################
class Outer:
def __init__(self):
self.name = "Outer Class"
class Inner:
def __init__(self):
self.name = "Inner Class"
def display(self):
print("This is the inner class")
outer = Outer()
print(outer.name)
# کلاس داخلی  کلاسی است که درون کلاس دیگری تعریف شده
#########################################################
class Outer:
def __init__(self):
self.name = "Outer"
class Inner:
def __init__(self):
self.name = "Inner"
def display(self):
print("Hello from inner class")
outer = Outer()
inner = outer.Inner()
inner.display()
# برای دسترسی به کلاس داخلی ابتدا یک شی از کلاس خراجی ایجاد میکنیم و سپس یک شی از کلاس داخلی میسازیم
############################################
class Outer:
def __init__(self):
self.name = "Emil"
class Inner:
def __init__(self, outer):
self.outer = outer
def display(self):
print(f"Outer class name:
{self.outer.name}")
outer = Outer()
inner = outer.Inner(outer)
inner.display()
# کلاس های داخلی در پایتون به طور خودکار به نمونه کلاس بیرونی دسترسی ندارد
# اگر میخواهیم کلاس داخلی به کلاس خارجی دسترسی پیدا کند باید نمونه کلاس خارجی را به عنوان پارامتر ارسال کنیم
################################################
class Car:
def __init__(self, brand, model):
self.brand = brand
self.model = model
self.engine = self.Engine()
class Engine:
def __init__(self):
self.status = "Off"
def start(self):
self.status = "Running"
print("Engine started")
def stop(self):
self.status = "Off"
print("Engine stopped")
def drive(self):
if self.engine.status == "Running":
print(f"Driving the {self.brand} {self.model}")
else:
print("Start the engine first!")
car = Car("Toyota", "Corolla")
car.drive()
car.engine.start()
car.drive()
# مثال عملی     از یک کلاس داخلی برای نمایسش موتور ماشین استفاده کنید
######################################################
class Computer:
def __init__(self):
self.cpu = self.CPU()
self.ram = self.RAM()
class CPU:
def process(self):
print("Processing data...")
class RAM:
def store(self):
print("Storing data...")
computer = Computer()
computer.cpu.process()
computer.ram.store()
# یک کلاس میتواند چندین کلاس داخلی داشته باشد
####################################
چند ریختی پایتون
# کلمه چند ریختی در پایتون به معنی اشکال متعدد و در برنامه نویسی به متدها توابع عملگرهایی با نام یکسان اشارهع دارد که میتواند روی اشیایا کلاس های زیادی اجزا شوند
#######################################
class Car:
def __init__(self, brand, model):
self.brand = brand
self.model = model
def move(self):
print("Drive!")
class Boat:
def __init__(self, brand, model):
self.brand = brand
self.model = model
def move(self):
print("Sail!")
class Plane:
def __init__(self, brand, model):
self.brand = brand
self.model = model
def move(self):
print("Fly!")
car1 = Car("Ford", "Mustang")
#Create a Car object
boat1 = Boat("Ibiza", "Touring 20") #Create a Boat object
plane1 = Plane("Boeing", "747")
#Create a Plane object
for x in (car1, boat1, plane1):
x.move()
# کلاس های مختلف با روش یکسان
##########################################
class Vehicle:
def __init__(self, brand, model):
self.brand = brand
self.model = model
def move(self):
print("Move!")
class Car(Vehicle):
pass
class Boat(Vehicle):
def move(self):
print("Sail!")
class Plane(Vehicle):
def move(self):
print("Fly!")
car1 = Car("Ford", "Mustang")
#Create a Car object
boat1 = Boat("Ibiza", "Touring 20") #Create a Boat object
plane1 = Plane("Boeing", "747")
#Create a Plane object
for x in (car1, boat1, plane1):
print(x.brand)
print(x.model)
x.move()
# چند ریختی کلاس وراثت
#######################################