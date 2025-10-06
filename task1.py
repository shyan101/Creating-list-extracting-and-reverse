students = dict(Raju=66, Shivam=76, Karan=82, Shaan=77, Zayd=88, Neha=61, Sachin=56, Raj=70)

name = input("Enter the student's name: ")

if name in students:
    print(name+"'s marks:",students[name])
else:
    print("Student not found")