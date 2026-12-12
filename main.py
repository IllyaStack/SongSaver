#
print("Hello!\nThis is programm for save your musical ideas!\n")
job = True
while job:
    choice = int(input("1-Create Idea\n2-Save Idea\n3-Look Idea`s\n0-Exit\n"))
    numbers = ['1','2','3','4','5','6','7','8','9','0']
    names = []
    keys = []
    bpms = []
    sizes = []
    if str(choice) in numbers:
        if choice == 1:
            newname = str(input("Name of your song: "))
            newkey = str(input("Key of your song: "))
            newbpm = str(input("Bpm of your song: "))
            newsize = str(input("Size of your song: "))
            names += newname
            keys += newkey
            bpms += newbpm
            sizes += newsize
        if choice == 2:
            print("Now it`s not work!")
        if choice == 3:
            for i in range(len(names)):
                print("\tName\tKey\tBpm\tSize")
                print(i+"\t"+names[i]+"\t"+keys[i]+"\t"+bpms[i]+"\t"+sizes[i])
        if choice == 0:
            job = False
        else:
            print("Wrong Choice!")
    else:
        print("Wrong Choice!")