subject1=90
subject2=75
subject3=87
subject4=96
subject5=88

totalmark =(subject1+subject2+subject3+subject4+subject5)
print(totalmark,"total mark")
percentage= totalmark/500*100
print(percentage,"percentage")
if percentage<=60:
 print("grade,D")
elif percentage<=70:
 print("grade_c")
elif percentage<= 80:
 print("grade_b")
elif percentage<=100:
 print("grade_a")
else:
 print("fail")


