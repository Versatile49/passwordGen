import random
import string
from termcolor import colored
from pyfiglet import Figlet
title=Figlet(font="slant",justify="center")
print(colored(title.renderText("Password Generator"),"cyan"))
total = string.ascii_letters + string.digits 
length = int(input("Enter the length of the password: "))
password = ''.join(random.sample(total, length))
print("Generated password: ", colored(password, "green"))
