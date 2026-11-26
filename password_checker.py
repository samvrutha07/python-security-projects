rd =  input("Enter a password to test: ")

if len(password) < 8:
  print("Weak: Password must be at least 8 characters long.")
elif password.isalpha() or password.isdigit():
  print("Medium: Mix both letters and numbers for better security.")
else:
  print("Strong: Good mix of characters!")
