yosh = int(input("yosh kiriting: "))
if yosh <= 0 :
    print("bunday yosh yoq1")
elif yosh < 8:
    print("bokcha o'quvchisi")
elif yosh < 18 :
    print("maktab o'quvchisi")
elif yosh >= 110:
    print("bunday yosh yoq")
elif yosh > 18-63:
    print("ish")
elif yosh < 63-110:
    print("nafaqa")
else:
    print("o'lgan")



lganyosh = int(input("Yosh kiriting: "))

if yosh <= 0:
    print("Bunday yosh yo‘q")
elif yosh < 7:
    print("Bog‘cha o‘quvchisi")
elif yosh < 18:
    print("Maktab o‘quvchisi")
elif yosh < 63:
    print("Ish")
elif yosh < 110:
    print("Nafaqa")
else:
    print("Bunday yosh yo‘q")
