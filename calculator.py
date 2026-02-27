import math
satisfecho = True
class calculator:

    
    def suma(num1,num2):
        return num1 + num2
    
    def resta(num1,num2):
        return num1 - num2
    
    def multi(num1,num2):
        return num1 * num2
    
    def dividir(num1,num2):
        return num1 / num2
    
    def potencia(num1,num2):
        return num1**num2
    
    def raiz(num1,num2):
        return num1** (1/num2)
    
    def log(num1,num2):
        return math.log(num2,num1)

while satisfecho == True:
    respuesta = ""
    Ans = ""
    opcion = ""
    print("""---- Calculadora -----
          Que tu quiere hacer?
          1. sumar
          2. restar
          3. multiplicar
          4. dividir
          5. potenciar
          6. raiz
          7. logaritmo
          8. logaritmo natural
          9. seno
          10. coseno
          11. tangente""")
    opcion = int(input("Opcion: "))
    num1 = float(input("Numero 1: "))
    num2 = float(input("Numero 2: "))

    match opcion:
        case 1:
            Ans = float(calculator.suma(num1,num2))
        case 2:
            Ans = calculator.resta(num1,num2)
        case 3:
            Ans = calculator.multi(num1, num2)
        case 4:
            Ans = calculator.dividir(num1,num2)

    print(Ans)

    print("Tu estas satisfecho?")
    respuesta = input()
    if respuesta =="si":
        break
    else:
        continue