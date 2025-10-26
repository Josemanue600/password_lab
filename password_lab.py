#tilines fc
contraseñas_guardadas = []
contraseñas_analizadas = []
contraseñas_debiles = 0
contraseñas_seguras = 0
contraseñas_basicas = 0

numeros = ["0","1","2","3","4","5","6","7","8","9"]


longitud = 8


caracteres = ["@","$","/","(",")","!","&","*","_","-"]






saludo = input("ingresa tu nombre ")
print("hola",saludo," tu cuenta a sido hackeado depositame 5,000,000 varos para recuperarla,")

contraseñas_simples = ["123","aeiou", "chivas","contraseña", "321"]

def contraseñas():
    pruebas = 1
    contraseñas_a_probar = int(input("cuantas contraseñas deseas ingresar? "))
    contraseñas_analizadas.append(contraseñas_a_probar)
    while pruebas <= contraseñas_a_probar:
        contraseña = input("ingrese contraseña ")


        contraseñas_guardadas.append(contraseña)
        pruebas += 1


            


acciones = input(" pero ademas eso que deseas hacer hoy? [probar], [ver], [ver puntaje],[salir]")
while acciones != "salir":

    if acciones == "probar":
        contraseñas()

    elif acciones == "ver":
        print(contraseñas_guardadas)

    elif acciones == "ver puntaje":
        print(" despues de un fuerte analisis se concluyo que")
        for puntos in contraseñas_guardadas:
            puntaje = 0
            

            if puntos in contraseñas_simples:
                contraseñas_basicas += 1
                print(puntos,"fue encontrada en lista de contraseñas simples ")
                continue

            
            if len(puntos) >= longitud:
                puntaje += 1
                print("Longitud de ",puntos,len(puntos) >= longitud, "OK: +1 punto.")
            
                
            if any(c in numeros for c in puntos):
                puntaje += 1
                print(puntos,"  - Contiene números OK: +1 punto.")
                    

            if any(c in caracteres for c in puntos):
                puntaje += 1
                print(puntos,"  - Contiene caracteres especiales OK: +1 punto.")
                   
            if puntaje >= 2:
                contraseñas_seguras += 1
                print("por lo tanto la es contraseña segura")
            else:
                contraseñas_debiles +=1
                
                
            
    
            print("la contraseña",puntos,"tiene un puntaje de", puntaje)
        print("total de contraseñas analizadas: ", contraseñas_analizadas)
        print("total de contraseñas seguras: ",contraseñas_seguras)
        print("total de contraseñas debiles: ",contraseñas_debiles)
        print("total de contraseñas simples: ", contraseñas_basicas)
        
                
                    
    else:
        print("accion  inexistente")
    
    acciones = input(" quieres hacer algo mas hoy? [probar], [ver], [ver puntaje],[salir] ")
print("gracias por usar password_lab")

    