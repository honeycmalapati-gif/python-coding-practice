try :
    f = open("data.txt", "r")
except FileNotFoundError:
    print("file not found")
else:
    print(f.read())
    f.close()

finally:
    print("end of program")