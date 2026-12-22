def generate_report(records):
    if not records:
        print("records not availiable")
        return
    total_marks=0
    total_students=0
    for  name,marks in records:
        total_students+=1
        total_marks+=marks
        if marks>=85:
            print(marks,"GRADE A",name)
        elif marks>=50:
            print(marks,"GRADE B",name)
        else:
             print(marks,"GRADE C",name)
    print("average of class:-",round(total_marks/total_students,2))
    print("total marks:-",total_marks)
    print("total students:-",total_students)
generate_report(records= [
]
)            

generate_report(records= [
    ("Aarav", 88),
    ("Diya", 50),
    ("Kabir", 34),
    ("Meera", 92),
]
)                                   
