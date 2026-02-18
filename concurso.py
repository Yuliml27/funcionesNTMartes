#Crear una lista de 200 notas

#En python debo usar librerias para facilitar mi trabajo
import random

numeroAleatorio=random.randint(1,5)
print(f"El número generado fue: {numeroAleatorio}")

notas=[]
for i in range(5):
    nota=random.randint(1,5)
    #Cómo agrego un elemento a una lista
    notas.append(nota)


#Probando los métodos de las listas (List methods)
#notas.insert(0,45)
#notas.remove(2)
#notas.pop(0)
#print(notas)
#notas.sort(reverse=True)
#valor=notas.index(45)
notas.clear()
print(notas) 