import threading

def Display():
    print("Inside Display: ",threading.get_ident())

def main():
    print("Inside Main: ",threading.get_ident())

    tobj = threading.Thread(target = Display)

    tobj.start()

    Display()

if __name__ == "__main__":
    main()