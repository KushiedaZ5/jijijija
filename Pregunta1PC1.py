#Inicializamos la clase cursos donde almacenaremos la informacion de cada curso
class Cursos():
    def __init__(self,codigo,nombre,hora_inicio):
        self.codigo=codigo
        self.nombre=nombre
        self.hora_inicio=hora_inicio
objM=Cursos("MAT101","Matemáticas I","08:00")
objF=Cursos("FIS202","Física II","10:30")
objP=Cursos("PROG305","Programación Avanzada","09:15")
objH=Cursos("HIST110","Historia Universal","07:45")
objQ=Cursos("QUIM150","Química General","14:00")
###
cursos=[objM,objF,objP,objH,objQ]
### Guardamos los objetos en una lista de objetos denominada "cursos"
####
lista_horarios=[None]*5
for i in range (5):
    objL=cursos[i]
    lista_horarios[i]=objL.hora_inicio
print("Lista de horarios desorganizada")
print(lista_horarios)
## Creamos la lista de horarios, donde almacenaremos unicamente los horarios de cada curso

### Creamos las funciones que organizarán la lista, usando el merge sort##
def merge_organizacion(lista):
    if(len(lista)<=1):
        return lista
    mid=len(lista)//2
    izq=merge_organizacion(lista[:mid]) #Esta es la funcion recursiva que, divide la lista original en sublistas.
    der=merge_organizacion(lista[mid:])
    return merge_comparacion(izq,der) #Aqui se retorna la lista ya ordenada

def merge_comparacion(izq,der): #En esta funcion es donde las sublistas pasan a ser ordenadas y posteriormente,unificadas en una sola lista.
    lista_ordenada=[]
    i=0
    j=0
    while(len(izq)>i and len(der)>j):
        if(izq[i]<der[j]):
            lista_ordenada.append(izq[i])
            i+=1
        else:
            lista_ordenada.append(der[j])
            j+=1
    lista_ordenada.extend(izq[i:])
    lista_ordenada.extend(der[j:])
    return lista_ordenada

lista_horarios_ordenado=merge_organizacion(lista_horarios)
##### Creamos la funcion buscar, usando el horario
def buscar():
    curso=input("Ingresa el horario buscado(HH:MM): ")
    pos=-2
    i=-1
    for i in range(5):
        objPorBuscar=cursos[i]
        nombreCurso=objPorBuscar.hora_inicio
        if(curso==nombreCurso):
            pos=i
    if pos==-1:
        print("No existe dicho curso")
    else:
        print("Si existe, se procede a mostrar sus datos...")
        objZ=cursos[pos]
        print(objZ.codigo,objZ.nombre,objZ.hora_inicio)
print("Lista de horarios ordenada")
print(lista_horarios_ordenado)

######

### Imprimimos los datos del curso correspondiente, segun el horario ordenado
for i in lista_horarios_ordenado:
    for j in cursos:
        if i == j.hora_inicio:
            print(j.codigo, j.nombre, j.hora_inicio)


####


buscar()
