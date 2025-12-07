def show_History():
        file=open("History.txt",'r') 
        lines=file.readlines()
        if len(lines)==0:
            print("No history found!")
        else:
            for line in reversed(lines):
                print(line.strip())
        file.close()

def clear_history():
     file=open("Histrory.txt","w")
     file.close()
     print("History cleared.")

def save_to_history(equation,result):
     file=open("History.txt",'a')
     file.write(equation+"="+str(result)+"\n")

def calculate(user_input):
    parts=user_input.split()
    if len(parts) != 3:
        print("Invalid input.Use formate:number operator number(e.g 8+8)")
        return
    num1=float(parts[0])
    op=parts[1]
    num2=float(parts[2])

    if op == "+":
        result = num1+num2
    elif op == "-":
        result = num1-num2
    elif op == "*":
         result = num1*num2
    elif op == "/":
         if num2 ==0:
            print("cannot divide zero")
            return
         result=num1/num2
        
    else:
        print("Invalid operator.Use only + - * /")
        return
    if int(result) == result:
        result = int(result)
    print("Result:",result)
    save_to_history(user_input,result)

    
def main():
    print("----SIMPLE CALCULATION  (type history,clear or exit)")
    while True:
        user_input=input("Enter calculation (+ - * /) or command (history,clear or exist)")
        if user_input == 'exit':
            print("Goodbye")
            break
        elif user_input == "history":
             show_History()
        elif user_input == "clear":
            clear_history()
        else:
            calculate(user_input)

main()