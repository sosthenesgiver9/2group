def student_info(name,registration_number):
    print(f"my name is {name} and my registration number is {registration_number}")
    #positional argument
student_info("sabrina","37690/T.2025")
#keyword argument
student_info(name="sabrina",registration_number="37690/T.2025")
#default argument
def student_info(registration_number="37690/T.2025",name="sabrina"):
    print(f"my name is {name} and my registration number is {registration_number}")
student_info()
#call using *args and **kwargs
student_info(
    "37690/T.2025",
    "sabrina"
)