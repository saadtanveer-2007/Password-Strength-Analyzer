from analyzer import PasswordAnalyzer
from datetime import datetime
from colorama import Fore, init
init(autoreset=True)

print(Fore.CYAN + "=== Password Strength Analyzer ===")
print("Type 'exit' at any time to quit.")

while True:
    password=input(Fore.RED + " Enter a password to Analyze:")
    if password.lower()=="exit":
        print(Fore.CYAN+"GoodBye!")
        break

    analyzer=PasswordAnalyzer(password)

    score,strength,feedback=analyzer.analyze()

    print(Fore.BLUE+"--------------------------------------------")
    print(Fore.WHITE+f"Score: {score}/10")
    if( strength=="Weak"):           
        print(Fore.RED + f"Strength: {strength}")
    elif(strength=="Medium"):
        print(Fore.YELLOW + f"Strength: {strength}")
    else:
        print(Fore.GREEN + f"Strength: {strength}")

    print(Fore.MAGENTA+"Suggestions:")

    if len(feedback) == 0:
        print(Fore.LIGHTBLUE_EX+"- None. Your password is strong!")
    else:
        for item in feedback:
            print(Fore.YELLOW+"-", item)


    timestamp=datetime.now().strftime("%d-%m-%y %H:%M:%S")
    maskedpassword=analyzer.mask_password()

    try:
        with open("password_log.txt","a+") as f:
            f.seek(0)  #move to beginning of file

            if f.read() == "":
                f.write(f"{'Time':<20} | {'Masked Password':<20} | {'Score':<6} | {'Strength':<8}\n")
                f.write("-" * 70 + "\n")

            f.write(f"{timestamp:<20} | {maskedpassword:<20} | {str(score) + '/10':<6} | {strength:<8}\n")
            print(Fore.GREEN+"Result saved to password_log.txt")
    except Exception:
        print(Fore.RED+"Warning: could not save result to log file.")

    print(Fore.BLUE+"--------------------------------------------")
