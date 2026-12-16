def cal_grade(marks):
    if marks<0 and marks>100:
        raise ValueError("marks must be 0-100")
    if marks>=90:
        return "A"
    elif marks>=80:
        return "b"
    elif marks>=60:
        return "c"
    elif marks>40:
        return "d"
    else :
        return "F"
def add_std(roll_no,name,marks):
    if not roll_no and not name and not marks:
        raise ValueError("enter valid details")
    grade=cal_grade(marks)
    students={"roll_no":roll_no,
              "name":name,
              "marks":marks,
              "grade":grade
              }
    return students






