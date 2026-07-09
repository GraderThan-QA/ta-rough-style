def gpa_level(g):
 if not valid_gpa(g):return "Invalid GPA"
 if g>=3.8:r="Summa Cum Laude"
 elif g>=3.6:r="Magna Cum Laude"
 elif g>=3.4:r="Cum Laude"
 elif g<=1.8:r="Academic Probation"
 else:r="Passing"
 return r
def valid_gpa(g):return 0<=g<=4.0
