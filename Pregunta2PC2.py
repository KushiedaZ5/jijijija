class Nodo():
    def __init__(self,url,titulo,hora):
        self.dato=(str(url)+","+str(titulo)+","+(hora))
        self.url=url
        self.titulo=titulo
        self.hora=hora

        self.siguiente=None
        self.anterior=None

class ListaDoble():
    def __init__(self):
        self.cabecera=None
        self.cola=None
    
    def añadirDato(self,url,titulo,hora):
        nuevo=Nodo(url,titulo,hora)
        if(self.cabecera is None):
            self.cabecera=nuevo
            self.cola=nuevo
        else:
            self.cola.siguiente=nuevo
            nuevo.anterior=self.cola
            self.cola=nuevo
def continuarMenu():
    rsp = input("Desea continuar usando el menú? (S/N): ")
    while(rsp!="S" and rsp!="N"):
        print("Inserte correctamente (S/N)")
        rsp = input("Desea continuar usando el menú? (S/N): ")

    if rsp == "S":
        return -1
    else:
        print("Gracias por usar el menú del historial.")
        return 0

lista=ListaDoble()
lista.añadirDato("google.com","Google","10:00 AM")
lista.añadirDato("wikipedia.org","Wikipedia","10:05 AM")
lista.añadirDato("github.com","GitHub","10:10 AM")
lista.añadirDato("stackoverflow.com","Stack Overflow","10:15 AM")

def mostrarAdelante():
    print("[Inicio]")
    puntero=lista.cabecera
    while(puntero is not None):
        print(puntero.dato)
        puntero=puntero.siguiente
const=-1
puntero=lista.cabecera
while(const==-1):
    
    
    print("[1] Agregar una nueva página al final del historial")
    print("[2] Retroceder en el historial")
    print("[3] Avanzar en el historial")
    print("[4] Eliminar una página por su URL")
    print("[5] Buscar una página por URL o título")
    print("[6] Mostrar el historial completo")
    print("[7] Salir")
    rsp=int(input("Inserte la opcion deseada: "))
    if(rsp==1):
        url=input("Ingrese la url: ")
        nombre=input("Ingrese el nombre de la página: ")
        hora=input("Ingrese la hora de conexion (HH:MM AM/PM): ")
        lista.añadirDato(url,nombre,hora)
        mostrarAdelante()
        const=continuarMenu()
    if(rsp==2):
        print("Ahorita se encuentra en",puntero.dato)
        rsp1=input("Desea retroceder? (S/N): ")
        if(rsp1=="S" and puntero.anterior is not None):
            puntero=puntero.anterior
            print("Ahorita se encuentra en",puntero.dato)
            const=continuarMenu()
        else:
            print("No se puede retroceder(No hay anterior, o puso NO)")
            const=continuarMenu()
    if(rsp==3):
        print("Ahorita se encuentra en",puntero.dato)
        rsp1=input("Desea avanzar? (S/N): ")
        if(rsp1=="S" and puntero.siguiente is not None):
            puntero=puntero.siguiente
            print("Ahorita se encuentra en",puntero.dato)
            const=continuarMenu()
        else:
            print("No se puede avanzar(No hay siguiente, o puso NO)")
            const=-1
    if rsp == 4:
        busqueda = input("Inserte el url buscado: ")
        puntero_aux = lista.cabecera
        pos1 = 0  #Al igual que en buscar(), este variable indica si se pudo encontrar la url, aumentando en uno si es verdadero.

        while puntero_aux is not None:
            if busqueda == puntero_aux.url and pos1 == 0:
                print("Página encontrada y eliminada:", puntero_aux.dato)

                
                if puntero_aux.anterior is not None: #Con esto confirmamos que el puntero no està en la cabecera
                    puntero_aux.anterior.siguiente = puntero_aux.siguiente
                else:
                    lista.cabecera = puntero_aux.siguiente  #Aqui se confirma que es la cabecera

                if puntero_aux.siguiente is not None: #Con esto confirmamos que el puntero no està en la cola
                    puntero_aux.siguiente.anterior = puntero_aux.anterior
                else:
                    lista.cola = puntero_aux.anterior   #Aqui se confirma que es la cola

                
                if puntero == puntero_aux: #Aquí cambiamos de posicion el puntero por si se quedó en el nodo que se va a eliminar
                    if puntero_aux.siguiente is not None:
                        puntero = puntero_aux.siguiente
                    elif puntero_aux.anterior is not None:
                        puntero = puntero_aux.anterior
                    else:
                        puntero = None  

                pos1 = pos1 + 1
            puntero_aux = puntero_aux.siguiente

        if pos1 == 0:
            print("No se encontró la URL en el historial.")

        const = -1
    if(rsp==5):
        opcion=input("Elija el método de busqueda(URL/Titulo): ")
        if(opcion=="URL"):
            busqueda=input("Inserte el url buscado: ")
            puntero=lista.cabecera
            pos=-1
            while(puntero is not None):
                if(busqueda==puntero.url):
                    pos=0

                
                    const=-1
        
        
                puntero=puntero.siguiente
            if(pos==-1):
                print("No se encontró")
            else:
                print("SI se encontró")
        elif(opcion=="Titulo"):
            busqueda=input("Inserte el titulo buscado: ")
            puntero=lista.cabecera
            pos=-1
            while(puntero is not None):
                if(busqueda==puntero.titulo):
                    pos=0

                
                    const=-1
        
        
                puntero=puntero.siguiente
            if(pos==-1):
                print("No se encontró")
            else:
                print("SI se encontró")

    if(rsp==6):
        print("Mostrando el historial reciente....")
        mostrarAdelante()
        const=continuarMenu()
    if(rsp==7):
        const=0
        print("Gracias por usar el menú del historial.")
    