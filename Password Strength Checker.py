def check_password(password):
   score=0
   length_ok=len(password)>=12
   upper=any(char.isupper() for char in password)
   lower=any(char.islower() for char in password)
   digit=any(char.isdigit()for char in password)
   special=any(not char.isalnum()for char in password)
   if length_ok:
    score+=1
   else:
    print("The Password is short.") 
   if upper and lower:
    score+=1
   else:
    print("The Password does not contain Upper case letters.") 
   if digit:
    score+=1
   else:
    print("The Password has no Digit.") 
   if special:
    score+=1
   else:
    print("The Password has no Special Characters.")

   return f"Security Score: {score}/4"
print(check_password("abc@"))   