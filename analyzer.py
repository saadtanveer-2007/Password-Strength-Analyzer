class PasswordAnalyzer:
    def __init__(self,password):
        self.password = password.strip() 
        self.score=0
        self.feedback=[]

    def check_length(self):
        count=0
        for ch in self.password:
            count+=1

        if(8<=count<12):
            self.score+=2

        elif(count>=12):
            self.score+=3

        else:
            self.feedback.append("Increase password length to at least 8 characters")   
                 
    def check_uppercase(self):
        flag=False
        for ch in self.password:
            if(ch>='A' and ch<='Z'):
                flag=True
                break

        if(flag):
            self.score+=2

        else:
            self.feedback.append("Add at least one uppercase letter")            

    def check_lowercase(self):
        flag=False
        for ch in self.password:
            if(ch>='a' and ch<='z'):
                flag=True
                break

        if(flag):
            self.score+=1
        else:
            self.feedback.append("Add at least one lowercase letter")            
        

    def check_special_char(self):
        flag=False
        for ch in self.password:
            ascii_val=ord(ch)
            if not(48<=ascii_val<=57 or 65<=ascii_val<=90 or 97<=ascii_val<=122):
                flag=True
                break

        if(flag):
            self.score+=2
        else:
            self.feedback.append("Add at least one special character (!@#$%^&*)")    


    def check_digit(self):
        flag=False
        for ch in self.password:
            if(ch>='0' and ch<='9'):
                flag= True
                break

        if(flag):
            self.score+=2
        else:
            self.feedback.append("Add at least one number")        

    def get_strength_label(self):
        if(0<=self.score<=4):
            return "Weak"
        elif(5<=self.score<=7):
            return "Medium"
        else:
            return "Strong"

    def analyze(self):
        self.score = 0
        self.feedback = []
        self.check_length()
        self.check_uppercase()
        self.check_lowercase()
        self.check_digit()
        self.check_special_char()

        if self.password== "":
            self.feedback.append("Please enter a password.")

        strength = self.get_strength_label()
        return self.score, strength, self.feedback 

    def mask_password(self):
        first=self.password[0:2]
        star='*' *(len(self.password)-2)
        return first+star
