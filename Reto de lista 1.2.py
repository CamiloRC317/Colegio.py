cursos_validos=[0,1,2,3,4,5]
cursos_profes=[[],[],[],[],[],[]]
cursos_estudiantes=[[],[],[],[],[],[]]
lista_id_profe=[[],[],[],[],[],[]]
lista_id_estudiante=[[],[],[],[],[],[]]
todos_id=[]
tem_prom=[[],[],[],[],[],[]]#Ambas temporales para sacar el orden de los puestos sin modificar las listas originales
tem_id=[[],[],[],[],[],[]]
tem_nombre=[[],[],[],[],[],[]]
lista_contraseña_estudiante=[[],[],[],[],[],[]]
lista_contraseña_profesor=[[],[],[],[],[],[]]
lista_usuario_estudiante=[[],[],[],[],[],[]]
lista_usuario_profesor=[[],[],[],[],[],[]]
todos_usuarios=[]
lista_profesores_bloqueados=[]
lista_estudiantes_bloqueados=[]
matematicas=[[],[],[],[],[],[]]
español=[[],[],[],[],[],[]]
religion=[[],[],[],[],[],[]]
arte=[[],[],[],[],[],[]]
ingles=[[],[],[],[],[],[]]
sociales=[[],[],[],[],[],[]]
coment_mate=[[],[],[],[],[],[]]
coment_espa=[[],[],[],[],[],[]]
coment_reli=[[],[],[],[],[],[]]
coment_art=[[],[],[],[],[],[]]
coment_ing=[[],[],[],[],[],[]]
coment_soc=[[],[],[],[],[],[]]
promedios=[[],[],[],[],[],[]]#Este es de todos los estudiantes de un curso
prom_mate=[[],[],[],[],[],[]]
prom_espa=[[],[],[],[],[],[]]
prom_reli=[[],[],[],[],[],[]]
prom_art=[[],[],[],[],[],[]]
prom_ing=[[],[],[],[],[],[]]
prom_soc=[[],[],[],[],[],[]]
profes_mate=[[],[],[],[],[],[]]
profes_espa=[[],[],[],[],[],[]]
profes_reli=[[],[],[],[],[],[]]
profes_art=[[],[],[],[],[],[]]
profes_ing=[[],[],[],[],[],[]]
profes_soc=[[],[],[],[],[],[]]
id_profes_mate=[[],[],[],[],[],[]]
id_profes_espa=[[],[],[],[],[],[]]
id_profes_reli=[[],[],[],[],[],[]]
id_profes_art=[[],[],[],[],[],[]]
id_profes_ing=[[],[],[],[],[],[]]
id_profes_soc=[[],[],[],[],[],[]]
gano_perdio_mate=[[],[],[],[],[],[]]
gano_perdio_espa=[[],[],[],[],[],[]]
gano_perdio_reli=[[],[],[],[],[],[]]
gano_perdio_art=[[],[],[],[],[],[]]
gano_perdio_ing=[[],[],[],[],[],[]]
gano_perdio_soc=[[],[],[],[],[],[]]
hola=""
cursos=-1
gg=0
xxx=0
coordinador=0
usuario_coor=""
romper=0
caracteres_especiales = "!@#$%&*"
"""Agregar sistema de registro en estudiante segun su id, hacer cambios segun lo que dijo el instructor, bloqueo y desbloque de usuarios de estudiantes"""
import re
import random
import string
print("///////BIENVENIDO A LA ESCUELA ADSO.COM///////")
while True:
    print("///////MENU PRINCIPAL///////")
    print("Digite su rol ")
    print("1) Coordinador")
    print("2) Profesor")
    print("3) Estudiante")
    print("4) Finalizar programa")
    continuar=False
    while True:
        try:
            rol=int(input())
            if rol==1 or rol==2 or rol==3 or rol==4:
                break
            else:
                print("No valido")
        except:
            print("No valido")
    if rol==1:
        noti=0
        vvv=0
        while True:
            print("1)Iniciar sesion")
            print("2)Crear usuario")
            print("3)Salir")
            while True:
                try:
                    opt=int(input())
                    if opt==1 or opt==2 or opt==3:
                        break
                    else:
                        print("Digite solo las opciones mostradas anteriormente")
                except:
                    print("Solo numero")
            if opt==3:
                break
            elif opt==2 and coordinador==0:
                while True:
                    nombre_coordinador=input("Digite su nombre: ")
                    if re.match(r'^[A-Za-zÁÉÍÓÚáéíóúÑñ ]+$',nombre_coordinador):
                        use=nombre_coordinador.lower()
                        partes=use.split()
                        if len(partes)>=3:
                            break
                        else:
                            print("El nombre debe contener minimo 3 partes para ser registrado")
                    else:
                        print("No valido")
                print("Digite su cedula")
                while True:
                    try:
                        id_coor=int(input())
                        if id_coor>=999999 and id_coor<10000000000:
                            break
                        else:
                            print("Rango de numero de identificacion(7-10)")
                    except:
                        print("No valido")
                usuario=partes[0][0]+partes[1][0]+partes[2]
                while usuario in todos_usuarios:
                    extra = random.choice(caracteres_especiales)
                    usuario = usuario + extra
                todos_usuarios.append(usuario)
                contraseñas_generadas = set()

                longitud = 8
                contraseña_unica = ""

                while True:

                    mayus = random.choice(string.ascii_uppercase)
                    minus = random.choice(string.ascii_lowercase)
                    numero = random.choice(string.digits)
                    simbolo = random.choice("!@#$%^&*()-_=+?")
                    todos = string.ascii_letters + string.digits + "!@#$%^&*()-_=+?"
                    restantes = [random.choice(todos) for _ in range(longitud - 4)]
                    lista = [mayus, minus, numero, simbolo] + restantes
                    random.shuffle(lista)
                    contraseña = "".join(lista)
                    
                    if contraseña not in contraseñas_generadas:
                        contraseñas_generadas.add(contraseña)
                        contraseña_unica = contraseña
                        break
                usuario_coor=usuario
                contraseña_coor=contraseña_unica
                print("Digite una accion de palabra clave para recuperar la contraseña en caso de olvidarla")
                while True:
                    palabra_clave=input()
                    if not re.match(r'^[A-Za-zÁÉÍÓÚáéíóúÑñ ]+$',palabra_clave):
                        print("Esta opcion es obligatoria digite una palabra clave")
                    else:
                        romper=1
                        while True:
                            clave=input("Digite la palabra clave: ")
                            if not re.match(r'^[A-Za-zÁÉÍÓÚáéíóúÑñ ]+$',clave):
                                print("No valido, digite una clave por favor")
                            else:
                                break
                    if romper==1:
                        break
                print(f"Su usuario es {usuario}")
                print(f"Su contraseña es {contraseña_unica}")
                coordinador=1
                continue
            elif opt==2 and coordinador==1:
                print("Ya se registro el coordinador")
                continue
            elif opt==1:
                while True:
                    user_c=input("Digite su usuario de coordinador o (x)para salir: ")
                    if user_c=="x" or user_c=="X":
                        break
                    if user_c=="":
                        print("No digito nada")
                        continue
                    if user_c==usuario_coor:
                        pass_c=input("Digite su contraseña: ")
                        if pass_c==contraseña_coor:
                            print(f"Bienvenido coordinador {nombre_coordinador}")
                            continuar=True
                            vvv=1
                            break
                        else:
                            print("Contraseña incorrecta")
                            print("A olvidado su contraseña")
                            print("1) Si")
                            print("2) No")
                            while True:
                                try:
                                    olvido=int(input())
                                    if olvido==1 or olvido==2:
                                        break
                                    else:
                                        print("Digite una opcion de las anteriores")
                                except:
                                    print("Solo numeros")
                            if olvido==1:
                                print(f"Palabra clave: {palabra_clave}")
                                fff=input("Digite la clave de recuperacion: ")
                                if fff==clave:
                                    print(f"Su contraseña es: {contraseña_coor}")
                                    continue
                                else:
                                    print("Clave incorrecta")
                                    continue
                            else:
                                continue
                    else:
                        print("Usuario no existente")
                    break
                if vvv==1:
                    break
        while continuar:
            opcion1=True
            opcion3=True
            opcion5=True
            print("///////Menu de Coordinador///////")
            if lista_profesores_bloqueados and noti==0:
                noti=1
                print("Notificacion: Hay un usuario de profesor bloqueado")
            if lista_estudiantes_bloqueados and noti==0:
                noti=1
                print("Notificacion: Hay un usuario de estudiante bloqueado")
            print("Que actividad desea realizar")
            print("1)Registrar profesor a un curso")
            print("2)Eliminar profesor de un curso")
            print("3)Registrar estudiante a un curso")
            print("4)Eliminar estudiante de un curso")
            print("5)Cambiar las notas de un estudiante")
            print("6)Recibir informe de un curso")
            print("7)Ver puesto del estudiante dentro del salon")
            print("8)Ver listado de estudiantes que ganaron el año")
            print("9)Ver listado de estudiantes que perdieron el año")
            print("10)Desbloquear usuarios")
            print("11)Cerrar sesion")
            while True:
                try:
                    opcion_coor=int(input())
                    if opcion_coor>0 and opcion_coor<=11:
                        break
                    else:
                        print("Digite una de las opciones mencionadas anteriormente")
                except:
                    print("Digite solo las opciones mostradas anteriormente")
#--------------Registrar profesor a un curso----------------
            if opcion_coor==1:
                while opcion1:
                    while True:
                        print("Digite el curso al que le desea registrar un profesor (6,7,8,9,10,11)")
                        print("Digite 0 para salir")
                        while True:
                            try:
                                cursos=int(input())
                                cursos=cursos-6
                                break
                            except:
                                print("No valido")
                        if cursos==-6:
                            break
                        if cursos not in cursos_validos:
                            print("No valido")
                            continue
                        break
                    if cursos==-6:
                        break
                    while True:
                        nombre_profe=input("Digite el nombre del profesor: ")
                        if re.match(r'^[A-Za-zÁÉÍÓÚáéíóúÑñ ]+$',nombre_profe):
                            partes=nombre_profe.split()
                            if len(partes)>=3:
                                break
                            else:
                                print("El nombre debe contener minimo 3 partes para ser registrado")
                        else:
                            print("No valido")
                    while True:
                        try:
                            id_profe=int(input("Digte el numero de identificacion del profesor: "))
                            if id_profe>=999999 and id_profe<10000000000:
                                break
                            else:
                                print("Rango de identificacion (7-10)")
                        except:
                            print("No valido")
                    nopasa=0
                    iii=0
                    for k in range(len(lista_id_estudiante)):
                        if id_profe in lista_id_estudiante[k]:
                            iii=1
                            break
                    if iii==1:
                        print("Este numero de identificacion ya se uso anteriormente en un estudiante")
                        continue
                    for w in range(len(lista_id_profe)):
                        if id_profe in lista_id_profe[w]:
                            indice=lista_id_profe[w].index(id_profe)
                            if cursos_profes[w][indice]==nombre_profe:
                                break
                            else:
                                print("Este numero de documento fue registrado en nombre de otra persona")
                                nopasa=1
                                break
                    if nopasa==1:
                        continue
                    if cursos==-6:
                        break
                    if id_profe in lista_id_profe[cursos]:
                        print("Este profesor ya fue asignado antes a este curso")
                        break
                    for w in range(len(lista_id_profe)):
                        if id_profe in lista_id_profe[w]:
                            
                            print("Este profesor ya fue asignado a un curso, desea asignarle otro")
                            print("1)Si")
                            print("2)No")
                            while True:
                                try:
                                    qq=int(input())
                                    if qq==1 or qq==2:
                                        break
                                    else:
                                        print("No valido")
                                except:
                                    print("No valido")
                            if qq==1:
                                break
                            if qq==2:
                                nopasa=2
                                break
                    if id_profe==id_coor:
                        print("Este numero de documento esta usado por otra persona")
                        continue
                    if nopasa==2:
                        continue
                    print("Seleccione una o varias competencias que le asignara ej:(2) o (123)")
                    print("1)Matematicas")
                    print("2)Español")
                    print("3)Religion")
                    print("4)Arte")
                    print("5)Ingles")
                    print("6)Sociales")
                    while True:
                        try:
                            opt=input()
                            if all(c in "123456" for c in opt):
                                break
                            else:
                                print("por favor selecione una delas opciones anteriores ")
                        except:
                            print("No valido")
                    nada=""
                    A1=0
                    if "1"in opt:
                        if len(id_profes_mate[cursos])==0:
                            profes_mate[cursos].append(nombre_profe)
                            cursos_profes[cursos].append(nombre_profe)
                            lista_usuario_profesor[cursos].append(nada)
                            lista_id_profe[cursos].append(id_profe)
                            id_profes_mate[cursos].append(id_profe)
                            todos_id.append(id_profe)
                            lista_contraseña_profesor[cursos].append(nada)
                            print("Profesor registrado correctamente en matematicas")
                        else:
                            print("No puede asignar mas de uno en matematicas")
                    if "2"in opt:
                        if len(id_profes_espa[cursos])==0:
                            profes_espa[cursos].append(nombre_profe)
                            cursos_profes[cursos].append(nombre_profe)
                            lista_usuario_profesor[cursos].append(nada)
                            lista_id_profe[cursos].append(id_profe)
                            id_profes_espa[cursos].append(id_profe)
                            lista_contraseña_profesor[cursos].append(nada)
                            todos_id.append(id_profe)
                            print("Profesor registrado correctamente en español")
                        else:
                            print("No puede asignar mas de uno en español")
                    if "3"in opt:
                        if len(id_profes_reli[cursos])==0:
                            profes_reli[cursos].append(nombre_profe)
                            cursos_profes[cursos].append(nombre_profe)
                            lista_usuario_profesor[cursos].append(nada)
                            lista_id_profe[cursos].append(id_profe)
                            id_profes_reli[cursos].append(id_profe)
                            lista_contraseña_profesor[cursos].append(nada)
                            todos_id.append(id_profe)
                            print("Profesor registrado correctamente en religion")
                        else:
                            print("No puede asignar mas de uno en religion")
                    if "4"in opt:
                        if len(id_profes_art[cursos])==0:
                            profes_art[cursos].append(nombre_profe)
                            cursos_profes[cursos].append(nombre_profe)
                            lista_usuario_profesor[cursos].append(nada)
                            lista_id_profe[cursos].append(id_profe)
                            lista_contraseña_profesor[cursos].append(nada)
                            id_profes_art[cursos].append(id_profe)
                            todos_id.append(id_profe)
                            print("Profesor registrado correctamente en arte")
                        else:
                            print("No puede asignar mas de uno en arte")
                    if "5"in opt:
                        if len(id_profes_ing[cursos])==0:
                            profes_ing[cursos].append(nombre_profe)
                            cursos_profes[cursos].append(nombre_profe)
                            lista_usuario_profesor[cursos].append(nada)
                            lista_id_profe[cursos].append(id_profe)
                            lista_contraseña_profesor[cursos].append(nada)
                            todos_id.append(id_profe)
                            id_profes_ing[cursos].append(id_profe)
                            print("Profesor registrado correctamente en ingles")
                        else:
                            print("No puede asignar mas de uno en ingles")
                    if "6"in opt:
                        if len(id_profes_soc[cursos])==0:
                            profes_soc[cursos].append(nombre_profe)
                            cursos_profes[cursos].append(nombre_profe)
                            lista_usuario_profesor[cursos].append(nada)
                            lista_id_profe[cursos].append(id_profe)
                            lista_contraseña_profesor[cursos].append(nada)
                            todos_id.append(id_profe)
                            id_profes_soc[cursos].append(id_profe)
                            print("Profesor registrado correctamente en sociales")
                        else:
                            print("No puede asignar mas de uno en sociales")
                    for i in range(6):
                        lista_usuario_profesor[i].append(nada)
                    print("Desea Seguir asignando profesores")
                    print("1)Continuar")
                    print("2)Finalizar")
                    while True:
                        try:
                            run_fin=int(input())
                            if run_fin==1 or run_fin==2:
                                break
                            else:
                                print("No valido")
                        except:
                            print("No valido")
                    if run_fin==2:
                        opcion1=False
#--------------Eliminar profesor de un curso--------------
            elif opcion_coor==2:
                gg=0
                while True:
                    while True:
                        try:
                            eliminar_curso=int(input("Digite el curso al que desea eliminarle los profesores(6,7,8,9,10,11)Salir:0) "))
                            eliminar_curso=eliminar_curso-6
                            if eliminar_curso in cursos_validos or eliminar_curso==-6:
                                break
                            else:
                                print("Digite las opciones correctamente")
                        except:
                            print("No valido")
                    if eliminar_curso==-6:
                        break
                    listo=[]
                    z=0
                    if not cursos_profes[eliminar_curso]:
                        print("No hay profesores en este curso")
                        continue
                    for g in cursos_profes[eliminar_curso]:
                        z += 1
                        if g not in listo and lista_id_profe[eliminar_curso][z-1] not in listo:
                            print(f"{z}) {g}")
                            print(f"Numero de documento: {lista_id_profe[eliminar_curso][z-1]}")
                            listo.append(lista_id_profe[eliminar_curso][z-1])
                            listo.append(g)
                    print(f"Digite el numero de documento del profesor al que desea eliminar del curso {eliminar_curso+6}")
                    print("Digite 0 para cancelar")
                    while True:
                        try:
                            eliminar_profe=int(input())
                            if eliminar_profe in lista_id_profe[eliminar_curso] or eliminar_profe==0:
                                break
                            else:
                                print("Digite una cedula de profesor correctamente o (0) para cancelar")
                        except:
                            print("No valido")
                    if eliminar_profe==0:
                        continue
                    else:
                        indice=lista_id_profe[eliminar_curso].index(eliminar_profe)
                    if eliminar_profe in lista_id_profe[eliminar_curso]:
                        while eliminar_profe in lista_id_profe[eliminar_curso]:
                            indice2=lista_id_profe[eliminar_curso].index(eliminar_profe)
                            cursos_profes[eliminar_curso].pop(indice2)
                            lista_id_profe[eliminar_curso].remove(eliminar_profe)
                            todos_id.remove(eliminar_profe)
                    lista_contraseña_profesor[eliminar_curso].pop(indice)
                    if lista_usuario_profesor[eliminar_curso][indice]:
                        todos_usuarios.remove(lista_usuario_profesor[eliminar_curso][indice])
                    lista_usuario_profesor[eliminar_curso].pop(indice)
                    if eliminar_profe in id_profes_mate[eliminar_curso]:
                        profes_mate[eliminar_curso].pop(0)
                        id_profes_mate[eliminar_curso].pop(0)
                    if eliminar_profe in id_profes_espa[eliminar_curso]:
                        profes_espa[eliminar_curso].pop(0)
                        id_profes_espa[eliminar_curso].pop(0)
                    if eliminar_profe in id_profes_reli[eliminar_curso]:
                        profes_reli[eliminar_curso].pop(0)
                        id_profes_reli[eliminar_curso].pop(0)
                    if eliminar_profe in id_profes_art[eliminar_curso]:
                        profes_art[eliminar_curso].pop(0)
                        id_profes_art[eliminar_curso].pop(0)
                    if eliminar_profe in id_profes_ing[eliminar_curso]:
                        profes_ing[eliminar_curso].pop(0)
                        id_profes_ing[eliminar_curso].pop(0)
                    if eliminar_profe in id_profes_soc[eliminar_curso]:
                        profes_soc[eliminar_curso].pop(0)
                        id_profes_soc[eliminar_curso].pop(0)
                    print(f"El profesor fue eliminado del curso {eliminar_curso+6}")
                    print("Desea eliminar otro profesor de algun curso")
                    print("1)Continuar")
                    print("2)Finalizar")
                    while True:
                        try:
                            opcion2=int(input())
                            if opcion2==1 or opcion2==2:
                                break
                            else:
                                print("No valido")
                        except:
                            print("No valido")
                    if opcion2==2:
                        break
#------------Registrar estudiante a un curso----------------
            elif opcion_coor==3:
                opcion3=True
                while opcion3:
                    nopasa=0
                    while True:
                        print("Digite el curso al que le desea registrar un estudiante (6,7,8,9,10,11)")
                        print("Digite 0 para salir")
                        while True:
                            try:
                                cursos=int(input())
                                cursos=cursos-6
                                break
                            except:
                                print("No valido")
                        if cursos==-6:
                            break
                        if cursos not in cursos_validos:
                            print("No valido")
                            continue
                        break
                    if cursos==-6:
                        break
                    while True:
                        nombre_estudiante=input("Digite el nombre del estudiante: ")
                        if re.match(r'^[A-Za-zÁÉÍÓÚáéíóúÑñ ]+$',nombre_estudiante):
                            partes=nombre_estudiante.split()
                            if len(partes)>=3:    
                                break
                            else:
                                print("El nombre debe contener minimo 3 partes para ser valido")
                        else:
                            print("No valido")
                    while True:
                        try:
                            id_estudiante=int(input("Digte el numero de identificacion del estudiante"))
                            if id_estudiante>=999999 and id_estudiante<10000000000:
                                break
                            else:
                                print("Rango de identificacion (7-10)")
                        except:
                            print("No valido")
                    iii=0
                    for k in range(len(lista_id_profe)):
                        if id_estudiante in lista_id_profe[k]:
                            iii=1
                            break
                    if iii==1:
                        print("Este numero de identificacion ya se uso anteriormente en un profesor")
                        continue
                    for w in range(len(lista_id_estudiante)):
                        if id_estudiante in lista_id_estudiante[w]:
                            indice=lista_id_estudiante[w].index(id_estudiante)
                            if cursos_estudiantes[w][indice]==nombre_estudiante:
                                break
                            else:
                                print("Este numero de documento fue registrado en nombre de otra persona")
                                nopasa=1
                                break
                    if id_estudiante==id_coor:
                        print("Este numero de documento fue registrado en nombre de otra persona")
                        continue
                    if nopasa==1:
                        continue
                    for w in range(len(lista_id_estudiante)):
                        if id_estudiante in lista_id_estudiante[w]:
                            print("Este estudiante ya fue asignado a un curso")
                            nopasa=2
                            break
                    if nopasa==2:
                        continue
                    nada=""
                    lista_contraseña_estudiante[cursos].append(nada)
                    lista_usuario_estudiante[cursos].append(nada)
                    cursos_estudiantes[cursos].append(nombre_estudiante)
                    lista_id_estudiante[cursos].append(id_estudiante)
                    todos_id.append(id_estudiante)
                    matematicas[cursos].append(0)
                    español[cursos].append(0)
                    religion[cursos].append(0)
                    arte[cursos].append(0)
                    ingles[cursos].append(0)
                    sociales[cursos].append(0)
                    prom_mate[cursos].append(0)
                    prom_espa[cursos].append(0)
                    prom_reli[cursos].append(0)
                    prom_art[cursos].append(0)
                    prom_ing[cursos].append(0)
                    prom_soc[cursos].append(0)
                    coment_mate[cursos].append(0)
                    coment_espa[cursos].append(0)
                    coment_reli[cursos].append(0)
                    coment_art[cursos].append(0)
                    coment_ing[cursos].append(0)
                    coment_soc[cursos].append(0)
                    gano_perdio_mate[cursos].append(0)
                    gano_perdio_espa[cursos].append(0)
                    gano_perdio_reli[cursos].append(0)
                    gano_perdio_art[cursos].append(0)
                    gano_perdio_ing[cursos].append(0)
                    gano_perdio_soc[cursos].append(0)
                    print("Registrado correctamente")
                    print("Desea Seguir asignando estudiantes")
                    print("1)Continuar")
                    print("2)Finalizar")
                    while True:
                        try:
                            run_fin=int(input())
                            if run_fin==1 or run_fin==2:
                                break
                            else:
                                print("No valido")
                        except:
                            print("No valido")
                    if run_fin==2:
                        opcion3=False
#----------------Eliminar estudiante de un curso--------------
            elif opcion_coor==4:
                while True:
                    while True:
                        try:
                            eliminar_curso=int(input("Digite el curso al que desea eliminarle los estudiantes 6,7,8,9,10,11 o (0)para finalizar: "))
                            eliminar_curso=eliminar_curso-6
                            if eliminar_curso in cursos_validos or eliminar_curso==-6:
                                break
                            else:
                                print("Digite las opciones correctamente")
                        except:
                            print("Digite las opciones correctamente")
                    if eliminar_curso==-6:
                        break
                    z=0
                    if cursos_estudiantes[eliminar_curso]:
                        z += 1
                        for g in cursos_estudiantes[eliminar_curso]:
                            indice=cursos_estudiantes[eliminar_curso].index(g)
                            print(f"{z}) {g}")
                            print(f"Numero de documento: {lista_id_estudiante[eliminar_curso][indice]}")
                        print("Digite el numero de documento del estudiante a eliminar o (0)para salir")
                        while True:
                            try:
                                id_eliminar=int(input())
                                if id_eliminar in lista_id_estudiante[eliminar_curso] or id_eliminar==0:
                                    break
                                else:
                                    print("Digite una opcion valida")
                            except:
                                print("No valido")
                        if id_eliminar==0:
                            continue
                        else:
                            indice=lista_id_estudiante[eliminar_curso].index(id_eliminar)
                            todos_id.remove(id_eliminar)
                            lista_id_estudiante[eliminar_curso].pop(indice)
                            cursos_estudiantes[eliminar_curso].pop(indice)
                            lista_contraseña_estudiante[eliminar_curso].pop(indice)
                            matematicas[eliminar_curso].pop(indice)
                            español[eliminar_curso].pop(indice)
                            religion[eliminar_curso].pop(indice)
                            arte[eliminar_curso].pop(indice)
                            ingles[eliminar_curso].pop(indice)
                            sociales[eliminar_curso].pop(indice)
                            prom_mate[eliminar_curso].pop(indice)
                            prom_espa[eliminar_curso].pop(indice)
                            prom_reli[eliminar_curso].pop(indice)
                            prom_art[eliminar_curso].pop(indice)
                            prom_ing[eliminar_curso].pop(indice)
                            prom_soc[eliminar_curso].pop(indice)
                            coment_mate[eliminar_curso].pop(indice)
                            coment_espa[eliminar_curso].pop(indice)
                            coment_reli[eliminar_curso].pop(indice)
                            coment_art[eliminar_curso].pop(indice)
                            coment_ing[eliminar_curso].pop(indice)
                            coment_soc[eliminar_curso].pop(indice)
                            gano_perdio_mate[eliminar_curso].pop(indice)
                            gano_perdio_espa[eliminar_curso].pop(indice)
                            gano_perdio_reli[eliminar_curso].pop(indice)
                            gano_perdio_art[eliminar_curso].pop(indice)
                            gano_perdio_ing[eliminar_curso].pop(indice)
                            gano_perdio_soc[eliminar_curso].pop(indice)
                            if lista_usuario_estudiante[eliminar_curso][indice]!="":
                                todos_usuarios.remove(lista_usuario_estudiante[eliminar_curso][indice])
                            lista_usuario_estudiante[eliminar_curso].pop(indice)
                    else:
                        print("No hay estudiantes en este curso")
                        continue
                    print("Desea eliminar otro estudiante de algun curso")
                    print("1)Continuar")
                    print("2)Finalizar")
                    while True:
                        try:
                            opcion4=int(input())
                            if opcion4==1 or opcion4==2:
                                break
                            else:
                                print("No valido")
                        except:
                            print("No valido")
                    if opcion4==2:
                        break
#----------------Modificar notas de los estudiantes---------------------------------------
            elif opcion_coor==5:
                while True:
                    print("Digite el curso en el que desea poner las notas o (0)para salir")
                    while True:
                        try:
                            cursos=int(input())
                            cursos=cursos-6
                            if cursos in cursos_validos or cursos==-6:
                                break
                            else:
                                print("Digite un curso valido 6,7,8,9,10,11 o 0 para salir")
                        except:
                            print("No valido")
                    if cursos==-6:
                        break
                    if not cursos_estudiantes[cursos]:
                        print("No hay estudiantes en este curso")
                        continue
                    pasa=0
                    continuar=True
                    selec_compe=0
                    if continuar:
                        print("Desea cambiar alguna nota de matematicas")
                        print("1)Cambiar")
                        print("2)No cambiar")
                        while True:
                            try:
                                opt=int(input())
                                if opt==1 or opt==2:
                                    pasa += 1
                                    break
                                else:
                                    print("Digite las opciones correctamente")
                            except:
                                print("No valido")
                        if opt==1:
                            selec_compe=1
                            continuar=False
                    if continuar:
                        print("Desea cambiar alguna nota de español")
                        print("1)Cambiar")
                        print("2)No cambiar")
                        while True:
                            try:
                                opt=int(input())
                                if opt==1 or opt==2:
                                    pasa += 1
                                    break
                                else:
                                    print("Digite las opciones correctamente")
                            except:
                                print("No valido")
                        if opt==1:
                            selec_compe=2
                            continuar=False
                    if continuar:
                        print("Desea cambiar alguna nota de religion")
                        print("1)Cambiar")
                        print("2)No cambiar")
                        while True:
                            try:
                                opt=int(input())
                                if opt==1 or opt==2:
                                    pasa += 1
                                    break
                                else:
                                    print("Digite las opciones correctamente")
                            except:
                                print("No valido")
                        if opt==1:
                            selec_compe=3
                            continuar=False
                    if continuar:
                        print("Desea cambiar alguna nota de arte")
                        print("1)Cambiar")
                        print("2)No cambiar")
                        while True:
                            try:
                                opt=int(input())
                                if opt==1 or opt==2:
                                    pasa += 1
                                    break
                                else:
                                    print("Digite las opciones correctamente")
                            except:
                                print("No valido")
                        if opt==1:
                            selec_compe=4
                            continuar=False
                    if continuar:
                        print("Desea cambiar alguna nota de ingles")
                        print("1)Cambiar")
                        print("2)No cambiar")
                        while True:
                            try:
                                opt=int(input())
                                if opt==1 or opt==2:
                                    pasa += 1
                                    break
                                else:
                                    print("Digite las opciones correctamente")
                            except:
                                print("No valido")
                        if opt==1:
                            selec_compe=5
                            continuar=False
                    if continuar:
                        print("Desea cambiar alguna nota de sociales")
                        print("1)Cambiar")
                        print("2)No cambiar")
                        while True:
                            try:
                                opt=int(input())
                                if opt==1 or opt==2:
                                    pasa += 1
                                    break
                                else:
                                    print("Digite las opciones correctamente")
                            except:
                                print("No valido")
                        if opt==1:
                            selec_compe=6
                            continuar=False
                    if selec_compe==1:
                        if not len(matematicas[cursos])==len(cursos_estudiantes[cursos]) and all(x!=0 for x in matematicas[cursos]):
                            print("Un profesor debe digitar las notas en matematicas a todos los estudiantes")
                            continue
                        while True:
                            d=0
                            print("Digite el numero del estudiante al que le modificara las notas")
                            for i in cursos_estudiantes[cursos]:
                                d += 1
                                print(f"{d}){i}")
                            while True:
                                try:
                                    selec_est=int(input())
                                    if selec_est>0 and selec_est<=d:
                                        selec_est=selec_est-1
                                        break
                                    else:
                                        print("Opcion de estudiante no valida")
                                except:
                                    print("No valido")
                            while True:
                                print(f"notas de matematicas de {cursos_estudiantes[cursos][selec_est]}")
                                print(f"Nota 1){matematicas[cursos][selec_est][0]}")
                                print(f"Nota 2){matematicas[cursos][selec_est][1]}")
                                print(f"Nota 3){matematicas[cursos][selec_est][2]}")
                                print("Digite el numero de la nota que desea cambiar")
                                while True:
                                    try:
                                        eliminar_nota=int(input())
                                        if eliminar_nota>=1 and eliminar_nota<=3:
                                            eliminar_nota=eliminar_nota-1
                                            break
                                        else:
                                            print("No valido")
                                    except:
                                        print("No valido")
                                while True:
                                    try:
                                        cambiar_nota=float(input("Digite la nota por la que la va a reemplazar"))
                                        if cambiar_nota>=0 and cambiar_nota<=10:
                                            break
                                        else:
                                            print("Rango de nota no valido (0-10)")
                                    except:
                                        print("No valido")
                                print("Desea dejar un comentario")
                                print("1)Si")
                                print("2)No")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            break
                                        else:
                                            print("No valido")
                                    except:
                                        print("No valido")
                                if opt==1:
                                    while True:
                                        comentario=input()
                                        if comentario!="":
                                            coment_mate[cursos][selec_est]=comentario
                                            break
                                        else:
                                            print("Escriba cualquier comentario para continuar")
                                else:
                                    coment_mate[cursos][selec_est]="Sin comentario"
                                matematicas[cursos][selec_est][eliminar_nota]=cambiar_nota
                                promedio=(matematicas[cursos][selec_est][0]+matematicas[cursos][selec_est][1]+matematicas[cursos][selec_est][2])/3
                                prom_mate[cursos][selec_est]=promedio
                                if promedio>=7:
                                    gano_perdio_mate[cursos][selec_est]=("Gano la asignatura")
                                else:
                                    gano_perdio_mate[cursos][selec_est]=("Perdio la asignatura")
                                print("Nota cambiada perfectamente")
                                print("Desea cambiar otra nota al estudiante")
                                print("1)Continuar")
                                print("2)Finalizar")
                                while True:
                                    try:
                                        elegir=int(input())
                                        if elegir==1 or elegir==2:
                                            break
                                        else:
                                            print("No valido")
                                    except:
                                        print("No valido")
                                if elegir==2:
                                    break
                            print("Desea actualizar las notas de matematicas a otro estudiante")
                            print("1)Continuar")
                            print("2)Finalizar")
                            while True:
                                try:
                                    salir=int(input())
                                    if salir==1 or salir==2:
                                        break
                                    else:
                                        print("No valido")
                                except:
                                    print("No valido")
                            if salir==2:
                                break
    #-----------------------------------------------------------------------------------------------------
                    elif selec_compe==2:
                        if not len(español[cursos])==len(cursos_estudiantes[cursos]) and all(x!=0 for x in español[cursos]):
                            print("Un profesor debe digitar las notas en español a todos los estudiantes")
                            continue
                        while True:
                            d=0
                            print("Digite el numero del estudiante al que le modificara las notas")
                            for i in cursos_estudiantes[cursos]:
                                d += 1
                                print(f"{d}){i}")
                            while True:
                                try:
                                    selec_est=int(input())
                                    if selec_est>0 and selec_est<=d:
                                        selec_est=selec_est-1
                                        break
                                    else:
                                        print("Opcion de estudiante no valida")
                                except:
                                    print("No valido")
                            while True:
                                print(f"notas de español de {cursos_estudiantes[cursos][selec_est]}")
                                print(f"Nota 1){español[cursos][selec_est][0]}")
                                print(f"Nota 2){español[cursos][selec_est][1]}")
                                print(f"Nota 3){español[cursos][selec_est][2]}")
                                print("Digite el numero de la nota que desea cambiar")
                                while True:
                                    try:
                                        eliminar_nota=int(input())
                                        if eliminar_nota>=1 and eliminar_nota<=3:
                                            eliminar_nota=eliminar_nota-1
                                            break
                                        else:
                                            print("No valido")
                                    except:
                                        print("No valido")
                                while True:
                                    try:
                                        cambiar_nota=float(input("Digite la nota por la que la va a reemplazar"))
                                        if cambiar_nota>=0 and cambiar_nota<=10:
                                            break
                                        else:
                                            print("Rango de nota no valido (0-10)")
                                    except:
                                        print("No valido")
                                print("Desea dejar un comentario")
                                print("1)Si")
                                print("2)No")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            break
                                        else:
                                            print("No valido")
                                    except:
                                        print("No valido")
                                if opt==1:
                                    while True:
                                        comentario=input()
                                        if comentario!="":
                                            coment_espa[cursos][selec_est]=comentario
                                            break
                                        else:
                                            print("Escriba cualquier comentario para continuar")
                                else:
                                    coment_espa[cursos][selec_est]="Sin comentario"
                                español[cursos][selec_est][eliminar_nota]=cambiar_nota
                                promedio=(español[cursos][selec_est][0]+español[cursos][selec_est][1]+español[cursos][selec_est][2])/3
                                prom_espa[cursos][selec_est]=promedio
                                if promedio>=7:
                                    gano_perdio_espa[cursos][selec_est]=("Gano la asignatura")
                                else:
                                    gano_perdio_espa[cursos][selec_est]=("Perdio la asignatura")
                                print("Nota cambiada perfectamente")
                                print("Desea cambiar otra nota al estudiante")
                                print("1)Continuar")
                                print("2)Finalizar")
                                while True:
                                    try:
                                        elegir=int(input())
                                        if elegir==1 or elegir==2:
                                            break
                                        else:
                                            print("No valido")
                                    except:
                                        print("No valido")
                                if elegir==2:
                                    break
                            print("Desea actualizar las notas de Español a otro estudiante")
                            print("1)Continuar")
                            print("2)Finalizar")
                            while True:
                                try:
                                    salir=int(input())
                                    if salir==1 or salir==2:
                                        break
                                    else:
                                        print("No valido")
                                except:
                                    print("No valido")
                            if salir==2:
                                break
    #-----------------------------------------------------------------------------------------------------
                    elif selec_compe==3:
                        if not len(religion[cursos])==len(cursos_estudiantes[cursos]) and all(x!=0 for x in religion[cursos]):
                            print("Un profesor debe digitar las notas en religion a todos los estudiantes")
                            continue
                        while True:
                            d=0
                            print("Digite el numero del estudiante al que le modificara las notas")
                            for i in cursos_estudiantes[cursos]:
                                d += 1
                                print(f"{d}){i}")
                            while True:
                                try:
                                    selec_est=int(input())
                                    if selec_est>0 and selec_est<=d:
                                        selec_est=selec_est-1
                                        break
                                    else:
                                        print("Opcion de estudiante no valida")
                                except:
                                    print("No valido")
                            while True:
                                print(f"notas de religion de {cursos_estudiantes[cursos][selec_est]}")
                                print(f"Nota 1){religion[cursos][selec_est][0]}")
                                print(f"Nota 2){religion[cursos][selec_est][1]}")
                                print(f"Nota 3){religion[cursos][selec_est][2]}")
                                print("Digite el numero de la nota que desea cambiar")
                                while True:
                                    try:
                                        eliminar_nota=int(input())
                                        if eliminar_nota>=1 and eliminar_nota<=3:
                                            eliminar_nota=eliminar_nota-1
                                            break
                                        else:
                                            print("No valido")
                                    except:
                                        print("No valido")
                                while True:
                                    try:
                                        cambiar_nota=float(input("Digite la nota por la que la va a reemplazar"))
                                        if cambiar_nota>=0 and cambiar_nota<=10:
                                            break
                                        else:
                                            print("Rango de nota no valido (0-10)")
                                    except:
                                        print("No valido")
                                print("Desea dejar un comentario")
                                print("1)Si")
                                print("2)No")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            break
                                        else:
                                            print("No valido")
                                    except:
                                        print("No valido")
                                if opt==1:
                                    comentario=input()
                                    while True:
                                        if comentario!="":
                                            coment_reli[cursos][selec_est]=comentario
                                            break
                                        else:
                                            print("Escriba cualquier comentario para continuar")
                                else:
                                    coment_reli[cursos][selec_est]="Sin comentario"
                                religion[cursos][selec_est][eliminar_nota]=cambiar_nota
                                promedio=(religion[cursos][selec_est][0]+religion[cursos][selec_est][1]+religion[cursos][selec_est][2])/3
                                prom_reli[cursos][selec_est]=promedio
                                if promedio>=7:
                                    gano_perdio_reli[cursos][selec_est]=("Gano la asignatura")
                                else:
                                    gano_perdio_reli[cursos][selec_est]=("Perdio la asignatura")
                                print("Nota cambiada perfectamente")
                                print("Desea cambiar otra nota al estudiante")
                                print("1)Continuar")
                                print("2)Finalizar")
                                while True:
                                    try:
                                        elegir=int(input())
                                        if elegir==1 or elegir==2:
                                            break
                                        else:
                                            print("No valido")
                                    except:
                                        print("No valido")
                                if elegir==2:
                                    break
                            print("Desea actualizar las notas de Religion a otro estudiante")
                            print("1)Continuar")
                            print("2)Finalizar")
                            while True:
                                try:
                                    salir=int(input())
                                    if salir==1 or salir==2:
                                        break
                                    else:
                                        print("No valido")
                                except:
                                    print("No valido")
                            if salir==2:
                                break
    #-----------------------------------------------------------------------------------------------------
                    elif selec_compe==4:
                        if not len(arte[cursos])==len(cursos_estudiantes[cursos]) and all(x!=0 for x in arte[cursos]):
                            print("Un profesor debe digitar las notas en arte a todos los estudiantes")
                            continue
                        while True:
                            d=0
                            print("Digite el numero del estudiante al que le modificara las notas")
                            for i in cursos_estudiantes[cursos]:
                                d += 1
                                print(f"{d}){i}")
                            while True:
                                try:
                                    selec_est=int(input())
                                    if selec_est>0 and selec_est<=d:
                                        selec_est=selec_est-1
                                        break
                                    else:
                                        print("Opcion de estudiante no valida")
                                except:
                                    print("No valido")
                            while True:
                                print(f"notas de arte de {cursos_estudiantes[cursos][selec_est]}")
                                print(f"Nota 1){arte[cursos][selec_est][0]}")
                                print(f"Nota 2){arte[cursos][selec_est][1]}")
                                print(f"Nota 3){arte[cursos][selec_est][2]}")
                                print("Digite el numero de la nota que desea cambiar")
                                while True:
                                    try:
                                        eliminar_nota=int(input())
                                        if eliminar_nota>=1 and eliminar_nota<=3:
                                            eliminar_nota=eliminar_nota-1
                                            break
                                        else:
                                            print("No valido")
                                    except:
                                        print("No valido")
                                while True:
                                    try:
                                        cambiar_nota=float(input("Digite la nota por la que la va a reemplazar"))
                                        if cambiar_nota>=0 and cambiar_nota<=10:
                                            break
                                        else:
                                            print("Rango de nota no valido (0-10)")
                                    except:
                                        print("No valido")
                                print("Desea dejar un comentario")
                                print("1)Si")
                                print("2)No")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            break
                                        else:
                                            print("No valido")
                                    except:
                                        print("No valido")
                                if opt==1:
                                    while True:
                                        comentario=input()
                                        if comentario!="":
                                            coment_art[cursos][selec_est]=comentario
                                            break
                                        else:
                                            print("Escriba cualquier comentario para continuar")
                                else:
                                    coment_art[cursos][selec_est]="Sin comentario"
                                arte[cursos][selec_est][eliminar_nota]=cambiar_nota
                                promedio=(arte[cursos][selec_est][0]+arte[cursos][selec_est][1]+arte[cursos][selec_est][2])/3
                                prom_art[cursos][selec_est]=promedio
                                if promedio>=7:
                                    gano_perdio_art[cursos][selec_est]=("Gano la asignatura")
                                else:
                                    gano_perdio_art[cursos][selec_est]=("Perdio la asignatura")
                                print("Nota cambiada perfectamente")
                                print("Desea cambiar otra nota al estudiante")
                                print("1)Continuar")
                                print("2)Finalizar")
                                while True:
                                    try:
                                        elegir=int(input())
                                        if elegir==1 or elegir==2:
                                            break
                                        else:
                                            print("No valido")
                                    except:
                                        print("No valido")
                                if elegir==2:
                                    break
                            print("Desea actualizar las notas de Arte a otro estudiante")
                            print("1)Continuar")
                            print("2)Finalizar")
                            while True:
                                try:
                                    salir=int(input())
                                    if salir==1 or salir==2:
                                        break
                                    else:
                                        print("No valido")
                                except:
                                    print("No valido")
                            if salir==2:
                                break
    #-----------------------------------------------------------------------------------------------------
                    elif selec_compe==5:
                        if len(ingles[cursos])==len(cursos_estudiantes[cursos]) and all(x!=0 for x in ingles[cursos]):
                            print("Un profesor debe digitar las notas en ingles a todos los estudiantes")
                            continue
                        while True:
                            d=0
                            print("Digite el numero del estudiante al que le modificara las notas")
                            for i in cursos_estudiantes[cursos]:
                                d += 1
                                print(f"{d}){i}")
                            while True:
                                try:
                                    selec_est=int(input())
                                    if selec_est>0 and selec_est<=d:
                                        selec_est=selec_est-1
                                        break
                                    else:
                                        print("Opcion de estudiante no valida")
                                except:
                                    print("No valido")
                            while True:
                                print(f"notas de ingles de {cursos_estudiantes[cursos][selec_est]}")
                                print(f"Nota 1){ingles[cursos][selec_est][0]}")
                                print(f"Nota 2){ingles[cursos][selec_est][1]}")
                                print(f"Nota 3){ingles[cursos][selec_est][2]}")
                                print("Digite el numero de la nota que desea cambiar")
                                while True:
                                    try:
                                        eliminar_nota=int(input())
                                        if eliminar_nota>=1 and eliminar_nota<=3:
                                            eliminar_nota=eliminar_nota-1
                                            break
                                        else:
                                            print("No valido")
                                    except:
                                        print("No valido")
                                while True:
                                    try:
                                        cambiar_nota=float(input("Digite la nota por la que la va a reemplazar"))
                                        if cambiar_nota>=0 and cambiar_nota<=10:
                                            break
                                        else:
                                            print("Rango de nota no valido (0-10)")
                                    except:
                                        print("No valido")
                                print("Desea dejar un comentario")
                                print("1)Si")
                                print("2)No")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            break
                                        else:
                                            print("No valido")
                                    except:
                                        print("No valido")
                                if opt==1:
                                    while True:
                                        comentario=input()
                                        if comentario!="":
                                            coment_ing[cursos][selec_est]=comentario
                                            break
                                        else:
                                            print("Escriba cualquier comentario para continuar")
                                else:
                                    coment_ing[cursos][selec_est]="Sin comentario"
                                ingles[cursos][selec_est][eliminar_nota]=cambiar_nota
                                promedio=(ingles[cursos][selec_est][0]+ingles[cursos][selec_est][1]+ingles[cursos][selec_est][2])/3
                                prom_ing[cursos][selec_est]=promedio
                                if promedio>=7:
                                    gano_perdio_ing[cursos][selec_est]=("Gano la asignatura")
                                else:
                                    gano_perdio_ing[cursos][selec_est]=("Perdio la asignatura")
                                print("Nota cambiada perfectamente")
                                print("Desea cambiar otra nota al estudiante")
                                print("1)Continuar")
                                print("2)Finalizar")
                                while True:
                                    try:
                                        elegir=int(input())
                                        if elegir==1 or elegir==2:
                                            break
                                        else:
                                            print("No valido")
                                    except:
                                        print("No valido")
                                if elegir==2:
                                    break
                            print("Desea actualizar las notas de Ingles a otro estudiante")
                            print("1)Continuar")
                            print("2)Finalizar")
                            while True:
                                try:
                                    salir=int(input())
                                    if salir==1 or salir==2:
                                        break
                                    else:
                                        print("No valido")
                                except:
                                    print("No valido")
                            if salir==2:
                                break
    #-----------------------------------------------------------------------------------------------------
                    elif selec_compe==6:
                        if not len(sociales[cursos])==len(cursos_estudiantes[cursos]) and all(x!=0 for x in sociales[cursos]):
                            print("Un profesor debe digitar las notas en sociales a todos los estudiantes")
                        while True:
                            d=0
                            print("Digite el numero del estudiante al que le modificara las notas")
                            for i in cursos_estudiantes[cursos]:
                                d += 1
                                print(f"{d}){i}")
                            while True:
                                try:
                                    selec_est=int(input())
                                    if selec_est>0 and selec_est<=d:
                                        selec_est=selec_est-1
                                        break
                                    else:
                                        print("Opcion de estudiante no valida")
                                except:
                                    print("No valido")
                            while True:
                                print(f"notas de sociales de {cursos_estudiantes[cursos][selec_est]}")
                                print(f"Nota 1){sociales[cursos][selec_est][0]}")
                                print(f"Nota 2){sociales[cursos][selec_est][1]}")
                                print(f"Nota 3){sociales[cursos][selec_est][2]}")
                                print("Digite el numero de la nota que desea cambiar")
                                while True:
                                    try:
                                        eliminar_nota=int(input())
                                        if eliminar_nota>=1 and eliminar_nota<=3:
                                            eliminar_nota=eliminar_nota-1
                                            break
                                        else:
                                            print("No valido")
                                    except:
                                        print("No valido")
                                while True:
                                    try:
                                        cambiar_nota=float(input("Digite la nota por la que la va a reemplazar"))
                                        if cambiar_nota>=0 and cambiar_nota<=10:
                                            break
                                        else:
                                            print("Rango de nota no valido (0-10)")
                                    except:
                                        print("No valido")
                                print("Desea dejar un comentario")
                                print("1)Si")
                                print("2)No")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            break
                                        else:
                                            print("No valido")
                                    except:
                                        print("No valido")
                                if opt==1:
                                    while True:
                                        comentario=input()
                                        if comentario!="":
                                            coment_soc[cursos][selec_est]=comentario
                                            break
                                        else:
                                            print("Escriba cualquier comentario para continuar")
                                else:
                                    coment_soc[cursos][selec_est]="Sin comentario"
                                sociales[cursos][selec_est][eliminar_nota]=cambiar_nota
                                promedio=(sociales[cursos][selec_est][0]+sociales[cursos][selec_est][1]+sociales[cursos][selec_est][2])/3
                                prom_soc[cursos][selec_est]=promedio
                                if promedio>=7:
                                    gano_perdio_soc[cursos][selec_est]=("Gano la asignatura")
                                else:
                                    gano_perdio_soc[cursos][selec_est]=("Perdio la asignatura")
                                print("Nota cambiada perfectamente")
                                print("Desea cambiar otra nota al estudiante")
                                print("1)Continuar")
                                print("2)Finalizar")
                                while True:
                                    try:
                                        elegir=int(input())
                                        if elegir==1 or elegir==2:
                                            break
                                        else:
                                            print("No valido")
                                    except:
                                        print("No valido")
                                if elegir==2:
                                    break
                            print("Desea actualizar las notas de Sociales a otro estudiante")
                            print("1)Continuar")
                            print("2)Finalizar")
                            while True:
                                try:
                                    salir=int(input())
                                    if salir==1 or salir==2:
                                        break
                                    else:
                                        print("No valido")
                                except:
                                    print("No valido")
                            if salir==2:
                                break
                    elif pasa>0:
                        print("No cambio ninguna nota")
                    else:
                        print("No se han digitado notas para poder actualizar")
#----------------Recibir informe de un curso------------------
            elif opcion_coor==6:
                while opcion5:
                    print("Seleccione el tipo de informe que desea")
                    print("1)Profesores")
                    print("2)Estudiantes")
                    print("3)Salir")
                    while True:
                        try:
                            seleccion_informe=int(input())
                            if seleccion_informe==1 or seleccion_informe==2 or seleccion_informe==3:
                                break
                            else:
                                print("No valido")
                        except:
                            print("No valido")
                    if seleccion_informe==3:
                        opcion5=False
                        continue
                    elif seleccion_informe==1:
                        while True:
                            print("Digite el curso del que desea sacar el informe de los profesores (6,7,8,9,10,11)")
                            while True:
                                while True:
                                    try:
                                        selec_curso=int(input())
                                        selec_curso=selec_curso-6
                                        break
                                    except:
                                        print("No valido")
                                if selec_curso in cursos_validos:
                                    break
                                else:
                                    print("No valido")
                            if not lista_id_profe[selec_curso]:
                                print("No hay profesores registrados en este curso.")
                            else:
                                ya_paso=[]
                                for k in lista_id_profe[selec_curso]:
                                    indice=lista_id_profe[selec_curso].index(k)
                                    if lista_id_profe[selec_curso][indice] not in ya_paso:
                                        ya_paso.append(lista_id_profe[selec_curso][indice])
                                        print(f"Nombre: {cursos_profes[selec_curso][indice]}")
                                        print(f"Numero de documento: {lista_id_profe[selec_curso][indice]}")
                                        if lista_id_profe[selec_curso][indice] in id_profes_mate[selec_curso]:
                                            print("Competencia: Matematicas")
                                        if lista_id_profe[selec_curso][indice] in id_profes_espa[selec_curso]:
                                            print("Competencia: Español")
                                        if lista_id_profe[selec_curso][indice] in id_profes_reli[selec_curso]:
                                            print("Competencia: Religion")
                                        if lista_id_profe[selec_curso][indice] in id_profes_art[selec_curso]:
                                            print("Competencia: Arte")
                                        if lista_id_profe[selec_curso][indice] in id_profes_ing[selec_curso]:
                                            print("Competencia: Ingles")
                                        if lista_id_profe[selec_curso][indice] in id_profes_soc[selec_curso]:
                                            print("Competencia: Sociales")
                                        if lista_usuario_profesor[selec_curso][indice]=="":
                                            print("Este Profesor aun no tinene cuenta en el sistema")
                                        else:
                                            print(f"Usuario: {lista_usuario_profesor[selec_curso][indice]}")
                                            print(f"Contraseña: {lista_contraseña_profesor[selec_curso][indice]}")
                            print("Desea ver el informe de otro curso")
                            print("1)Continuar")
                            print("2)Finalizar")
                            while True:
                                try:
                                    opcion5=int(input())
                                    if opcion5==1 or opcion5==2:
                                        break
                                    else:
                                        print("No valido")
                                except:
                                    print("No valido")
                            if opcion5==2:
                                break
                    elif seleccion_informe==2:
                        pasar=True
                        while pasar:
                            while True:
                                try:
                                    cursos=int(input("Digite el curso del que desea ver el informe (6,7,8,9,10,11) o (0)para salir"))
                                    cursos=cursos-6
                                    if cursos in cursos_validos or cursos==-6:
                                        break
                                    else:
                                        print("Digite solo los cursos de 6 a 11 o (0)para salir")
                                except:
                                    print("No valido")
                            if cursos==-6:
                                break
                            if cursos_estudiantes[cursos]:
                                for indice in range(len(cursos_estudiantes[cursos])):
                                    print(f"Estudiante numero {indice+1}: <><>{cursos_estudiantes[cursos][indice]}<><>")
                                    salida="f"
                                    if matematicas[cursos][indice]!=0:
                                        print("--------Matematicas----------")
                                        print(f"Promedio) {prom_mate[cursos][indice]}")
                                        print(f"Estado de la competencia) {gano_perdio_mate[cursos][indice]}")
                                    else:
                                        print("Aun no tiene notas registradas en matematicas")
                                    if español[cursos][indice]!=0:
                                        print("--------Español----------")
                                        print(f"Promedio) {prom_espa[cursos][indice]}")
                                        print(f"Estado de la competencia) {gano_perdio_espa[cursos][indice]}")
                                    else:
                                        print("Aun no tiene notas registradas en español")
                                    if religion[cursos][indice]!=0:
                                        print("--------Religion----------")
                                        print(f"Promedio) {prom_reli[cursos][indice]}")
                                        print(f"Estado de la competencia) {gano_perdio_reli[cursos][indice]}")
                                    else:
                                        print("Aun no tiene notas registradas en religion")
                                    if arte[cursos][indice]!=0:
                                        print("--------Arte----------")
                                        print(f"Promedio) {prom_art[cursos][indice]}")
                                        print(f"Estado de la competencia) {gano_perdio_art[cursos][indice]}")
                                    else:
                                        print("Aun no tiene notas registradas en arte")
                                    if ingles[cursos][indice]!=0:
                                        print("--------Ingles----------")
                                        print(f"Promedio) {prom_ing[cursos][indice]}")
                                        print(f"Estado de la competencia) {gano_perdio_ing[cursos][indice]}")
                                    else:
                                        print("Aun no tiene notas registradas en ingles")
                                    if sociales[cursos][indice]!=0:
                                        print("--------Sociales----------")
                                        print(f"Promedio) {prom_soc[cursos][indice]}")
                                        print(f"Estado de la competencia) {gano_perdio_soc[cursos][indice]}")
                                    else:
                                        print("Aun no tiene notas registradas en sociales")
                            else:
                                print("Aun no se registran estudiantes en ese curso")
                    """ Hacer informe de estudiantes copiando el codigo de la opcion de informe en el menu de estudiantes"""
#---------------Ver puesto del estudiante dentro del salon------------------------
            elif opcion_coor==7:
                while True:
                    print("Digite el curso en el que desea ver el puesto de los estudiantes (6,7,8,9,10,11) o (0 para salir)")
                    while True:
                        try:
                            cursos=int(input())
                            cursos=cursos-6
                            if cursos in cursos_validos or cursos==-6:
                                break
                            else:
                                print("Digite solo los cursos 6,7,8,9,10,11 o 0 para salir")
                        except:
                            print("Solo 6,7,8,9,10,11 o 0 para salir")
                    if cursos==-6:
                        break
                    if any(x!=0 for x in matematicas[cursos]) and any(x!=0 for x in español[cursos]) and any(x!=0 for x in religion[cursos]) and any(x!=0 for x in arte[cursos]) and any(x!=0 for x in ingles[cursos]) and any(x!=0 for x in sociales[cursos]):
                        promedios=[[],[],[],[],[],[]]
                        for f in range(len(prom_mate[cursos])):
                            promedio_general=(prom_mate[cursos][f]+prom_espa[cursos][f]+prom_reli[cursos][f]+prom_art[cursos][f]+prom_ing[cursos][f]+prom_soc[cursos][f])/6
                            promedios[cursos].append(promedio_general)
                        datos = list(zip(promedios[cursos],cursos_estudiantes[cursos]))
                        datos.sort(reverse=True)
                        tem_prom[cursos],tem_nombre[cursos]= map(list, zip(*datos))
                        for i in range(len(tem_prom[cursos])):
                            print(f"{i+1}) {tem_nombre[cursos][i]}: {tem_prom[cursos][i]}")
                    else:
                        print("Todavia faltan notas por digitar en este curso")
#---------------Ver listado de estudiantes que ganaron el año-----------------------       
            elif opcion_coor==8:
                for a in range(len(cursos_estudiantes)):
                    M=0
                    E=0
                    R=0
                    A=0
                    I=0
                    S=0
                    ccc=0
                    if cursos_estudiantes[a]:
                        print(f"Curso: {a+6}")
                        for j in cursos_estudiantes[a]:
                            gano=0
                            perdio=0

                            indice=cursos_estudiantes[a].index(j)
                            if indice<len(prom_mate[a]):
                                if prom_mate[a][indice] and prom_mate[a][indice]!=0:
                                    if prom_mate[a][indice]>=7:
                                        gano += 1
                                    else:
                                        perdio +=1
                                else:
                                    M=1
                            else:
                                M=1
                            if indice<len(prom_espa[a]):
                                if prom_espa[a][indice] and prom_espa[a][indice]!=0:
                                    if prom_espa[a][indice]>=7:
                                        gano += 1
                                    else:
                                        perdio +=1
                                else:
                                    E=1
                            else:
                                E=1
                            if indice<len(prom_reli[a]):
                                if prom_reli[a][indice] and prom_reli[a][indice]!=0:
                                    if prom_reli[a][indice]>=7:
                                        gano += 1
                                    else:
                                        perdio +=1
                                else:
                                    R=1
                            else:
                                R=1
                            if indice<len(prom_art[a]):
                                if prom_art[a][indice]:
                                    if prom_art[a][indice]>=7:
                                        gano += 1
                                    else:
                                        perdio +=1
                            else:
                                A=1
                            if indice<len(prom_ing[a]):
                                if prom_ing[a][indice] and prom_ing[a][indice]!=0:
                                    if prom_ing[a][indice]>=7:
                                        gano += 1
                                    else:
                                        perdio +=1
                                else:
                                    I=1
                            else:
                                I=1
                            if indice<len(prom_soc[a]):
                                if prom_soc[a][indice] and prom_soc[a][indice]!=0:
                                    if prom_soc[a][indice]>=7:
                                        gano += 1
                                    else:
                                        perdio +=1
                                else:
                                    S=1
                            else:
                                S=1
                            if gano==6:
                                print(f"Nombre: {j} gano el año")
                    else:
                        ccc=1
                        print(f" El curso {a+6} no tiene estudiantes")
                        
                    if M==1 and ccc==0:
                        print("Falta digitar las notas de matematicas")
                    if E==1 and ccc==0:
                        print("Falta digitar las notas de español")
                    if R==1 and ccc==0:
                        print("Falta digitar las notas de religion")
                    if A==1 and ccc==0:
                        print("Falta digitar las notas de arte")
                    if I==1 and ccc==0:
                        print("Falta digitar las notas de ingles")
                    if S==1 and ccc==0:
                        print("Falta digitar las notas de sociales")
                    while True:
                        x=input("Digite (X) para continuar o(Y) para salir: ")
                        if x=="x" or x=="X" or x=="y" or x=="Y":
                            break
                        else:
                            print("!!!!!!!!!!")
                    if x=="Y" or x=="y":
                        break
#---------------Ver listado de estudiantes que perdieron el año---------------------
            elif opcion_coor==9:
                for a in range(len(cursos_estudiantes)):
                    M=0
                    E=0
                    R=0
                    A=0
                    I=0
                    S=0
                    ccc=0
                    if cursos_estudiantes[a]:
                        print(f"Curso: {a+6}")
                        for j in cursos_estudiantes[a]:
                            gano=0
                            perdio=0

                            indice=cursos_estudiantes[a].index(j)
                            if indice<len(prom_mate[a]):
                                if prom_mate[a][indice] and prom_mate[a][indice]!=0:
                                    if prom_mate[a][indice]<7:
                                        perdio +=1
                                    else:
                                        gano += 1
                                else:
                                    M=1
                            else:
                                M=1
                            if indice<len(prom_espa[a]):
                                if prom_espa[a][indice] and prom_espa[a][indice]!=0:
                                    if prom_espa[a][indice]<7:
                                        perdio +=1
                                    else:
                                        gano += 1
                                else:
                                    E=1
                            else:
                                E=1
                            if indice<len(prom_reli[a]):
                                if prom_reli[a][indice] and prom_reli[a][indice]!=0:
                                    if prom_reli[a][indice]<7:
                                        perdio +=1
                                    else:
                                        gano += 1
                                else:
                                    R=1
                            else:
                                R=1
                            if indice<len(prom_art[a]):
                                if prom_art[a][indice] and prom_art[a][indice]!=0:
                                    if prom_art[a][indice]<7:
                                        perdio +=1
                                    else:
                                        gano += 1
                                else:
                                    A=1
                            else:
                                A=1
                            if indice<len(prom_ing[a]):
                                if prom_ing[a][indice] and prom_ing[a][indice]!=0:
                                    if prom_ing[a][indice]<7:
                                        perdio +=1
                                    else:
                                        gano += 1
                                else:
                                    I=1
                            else:
                                I=1
                            if indice<len(prom_soc[a]):
                                if prom_soc[a][indice] and prom_soc[a][indice]!=0:
                                    if prom_soc[a][indice]<7:
                                        perdio +=1
                                    else:
                                        gano += 1
                                else:
                                    S=1
                            else:
                                S=1
                            if perdio>3 and M==0 and E==0 and R==0 and A==0 and I==0 and S==0:
                                print(f"Nombre: {j} perdio el año")
                            elif perdio<=3 and perdio>0 and M==0 and E==0 and R==0 and A==0 and I==0 and S==0:
                                print(f"Nombre: {j} perdio menos de 3 competencias, puede nivelar")
                    else:
                        ccc=1
                        print(f" El curso {a+6} no tiene estudiantes")
                        
                    if M==1 and ccc==0:
                        print("Falta digitar las notas de matematicas")
                    if E==1 and ccc0==0:
                        print("Falta digitar las notas de español")
                    if R==1 and ccc==0:
                        print("Falta digitar las notas de religion")
                    if A==1 and ccc==0:
                        print("Falta digitar las notas de arte")
                    if I==1 and ccc==0:
                        print("Falta digitar las notas de ingles")
                    if S==1 and ccc==0:
                        print("Falta digitar las notas de sociales")
                    while True:
                        x=input("Digite (X) para continuar o(Y) para salir: ")
                        if x=="x" or x=="X" or x=="y" or x=="Y":
                            break
                        else:
                            print("!!!!!!!!!!")
                    if x=="Y" or x=="y":
                        break
#---------------Desbloquear usuarios------------------------                
            elif opcion_coor==10:
                while True:
                    print("1)Ver usuarios bloqueados de profesores")
                    print("2)Ver usuarios bloqueados de estudiantes")
                    print("3)Salir")
                    while True:
                        try:
                            opt=int(input())
                            if opt==1 or opt==2 or opt==3:
                                break
                            else:
                                print("Digite las opciones correctamente")
                        except:
                            print("No valido")
                    if opt==3:
                        break
                    elif opt==1:
                        while True:
                            zzz=0
                            for f in lista_profesores_bloqueados:
                                for q in range(len(lista_usuario_profesor)):
                                    if f in lista_usuario_profesor[q]:
                                        zzz += 1
                                        indice=lista_usuario_profesor[q].index(f)
                                        nombre=cursos_profes[q][indice]
                                        idP=lista_id_profe[q][indice]
                                        contraseña=lista_contraseña_profesor[q][indice]
                                        print(f"Usuario bloqueado numero: {zzz}")
                                        for i in range(len(lista_id_profe)):
                                            if idP in lista_id_profe[i]:
                                                print(f"Curso {i+6}")
                                        print(f"Nombre: {nombre}")
                                        print(f"Numero de documento: {idP}")
                                        print(f"Usuario: {f}")
                                        print(f"Contraseña: {contraseña}")
                            if zzz==0:
                                print("No hay usuarios bloqueados")
                                break
                            print("Desea desbloquear algun usuario")
                            print("1)Si")
                            print("2)No")
                            while True:
                                try:
                                    opt=int(input())
                                    if opt==1 or opt==2:
                                        break
                                    else:
                                        print("Digite las opciones correctamente")
                                except:
                                    print("No valido")
                            if opt==2:
                                break
                            elif opt==1:
                                print("Digite el numero del usuario que desea desbloquear")
                                while True:
                                    try:
                                        Des_profe=int(input())
                                        if Des_profe>0 and Des_profe<=zzz:
                                            Des_profe=Des_profe-1
                                            break
                                        else:
                                            print("Digite las opciones correctamente")
                                    except:
                                        print("No valido")
                                for k in range(len(lista_usuario_profesor)):
                                    if lista_profesores_bloqueados[Des_profe] in lista_usuario_profesor[k]:
                                        cursos=k
                                lista_profesores_bloqueados.pop(Des_profe)
                                print("Usuario desbloqueado correctamente")
                                print("Desea cambiarle la contraseña")
                                print("1)Cambiar")
                                print("2)Finalizar")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            break
                                        else:
                                            print("Digite las opciones correctamente")
                                    except:
                                        print("No valido")
                                if opt==2:
                                    break
                                elif opt==1:
                                    contraseñas_generadas = set()
                                    longitud = 8
                                    contraseña_unica = ""

                                    while True:

                                        mayus = random.choice(string.ascii_uppercase)
                                        minus = random.choice(string.ascii_lowercase)
                                        numero = random.choice(string.digits)
                                        simbolo = random.choice("!@#$%^&*()-_=+?")
                                        todos = string.ascii_letters + string.digits + "!@#$%^&*()-_=+?"
                                        restantes = [random.choice(todos) for _ in range(longitud - 4)]
                                        lista = [mayus, minus, numero, simbolo] + restantes
                                        random.shuffle(lista)
                                        contraseña = "".join(lista)
                                        
                                        if contraseña not in contraseñas_generadas:
                                            contraseñas_generadas.add(contraseña)
                                            contraseña_unica = contraseña
                                            break
                                    lista_contraseña_profesor[cursos][indice]=contraseña_unica
                                    print(f"Nueva contraseña para el usuario creada: {contraseña_unica}")
                                    print("Desea continuar desbloqueando usuarios")
                                    print("1)Continuar")
                                    print("2)Finalizar")
                                    while True:
                                        try:
                                            opt=int(input())
                                            if opt==1 or opt==2:
                                                break
                                            else:
                                                print("Digite las opciones correctamente")
                                        except:
                                            print("No valido")
                                    if opt==1:
                                        continue
                                    else:
                                        break
                    elif opt==2:
                        while True:
                            zzz=0
                            for f in lista_estudiantes_bloqueados:
                                for q in range(len(lista_usuario_estudiante)):
                                    if f in lista_usuario_estudiante[q]:
                                        zzz += 1
                                        indice=lista_usuario_estudiante[q].index(f)
                                        nombre=cursos_estudiantes[q][indice]
                                        idP=lista_id_estudiante[q][indice]
                                        contraseña=lista_contraseña_estudiante[q][indice]
                                        print(f"Usuario bloqueado numero: {zzz}")
                                        for i in range(len(lista_id_estudiante)):
                                            if idP in lista_id_estudiante[i]:
                                                print(f"Curso {i+6}")
                                        print(f"Nombre: {nombre}")
                                        print(f"Numero de documento: {idP}")
                                        print(f"Usuario: {f}")
                                        print(f"Contraseña: {contraseña}")
                            if zzz==0:
                                print("No hay usuarios bloqueados")
                                break
                            print("Desea desbloquear algun usuario")
                            print("1)Si")
                            print("2)No")
                            while True:
                                try:
                                    opt=int(input())
                                    if opt==1 or opt==2:
                                        break
                                    else:
                                        print("Digite las opciones correctamente")
                                except:
                                    print("No valido")
                            if opt==2:
                                break
                            elif opt==1:
                                print("Digite el numero del usuario que desea desbloquear")
                                while True:
                                    try:
                                        Des_estudiante=int(input())
                                        if Des_estudiante>0 and Des_estudiante<=zzz:
                                            Des_estudiante=Des_estudiante-1
                                            break
                                        else:
                                            print("Digite las opciones correctamente")
                                    except:
                                        print("No valido")
                                for k in range(len(lista_usuario_estudiante)):
                                    if lista_estudiantes_bloqueados[Des_estudiante] in lista_usuario_estudiante[k]:
                                        cursos=k
                                lista_estudiantes_bloqueados.pop(Des_estudiante)
                                print("Usuario desbloqueado correctamente")
                                print("Desea cambiarle la contraseña")
                                print("1)Cambiar")
                                print("2)Finalizar")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            break
                                        else:
                                            print("Digite las opciones correctamente")
                                    except:
                                        print("No valido")
                                if opt==2:
                                    break
                                elif opt==1:
                                    contraseñas_generadas = set()
                                    longitud = 8
                                    contraseña_unica = ""

                                    while True:

                                        mayus = random.choice(string.ascii_uppercase)
                                        minus = random.choice(string.ascii_lowercase)
                                        numero = random.choice(string.digits)
                                        simbolo = random.choice("!@#$%^&*()-_=+?")
                                        todos = string.ascii_letters + string.digits + "!@#$%^&*()-_=+?"
                                        restantes = [random.choice(todos) for _ in range(longitud - 4)]
                                        lista = [mayus, minus, numero, simbolo] + restantes
                                        random.shuffle(lista)
                                        contraseña = "".join(lista)
                                        
                                        if contraseña not in contraseñas_generadas:
                                            contraseñas_generadas.add(contraseña)
                                            contraseña_unica = contraseña
                                            break
                                    lista_contraseña_estudiante[cursos][indice]=contraseña_unica
                                    print(f"Nueva contraseña para el usuario creada: {contraseña_unica}")
                                    print("Desea continuar desbloqueando usuarios")
                                    print("1)Continuar")
                                    print("2)Finalizar")
                                    while True:
                                        try:
                                            opt=int(input())
                                            if opt==1 or opt==2:
                                                break
                                            else:
                                                print("Digite las opciones correctamente")
                                        except:
                                            print("No valido")
                                    if opt==1:
                                        continue
                                    else:
                                        break

#---------------Cerrar sesion-------------------------------
            elif opcion_coor==11:
                continuar=False
#-----------------Rol Profesosr-----------------------------
    elif rol==2:
        continuar=True
        while continuar:
            pasar=True
            while pasar:
                no_sabe=0
                no_esta=0
                xxx=0
                gg=0
                print("1)Iniciar sesion")
                print("2)Crear usuario")
                print("3)Salir")
                while True:
                    try:
                        opt=int(input())
                        if opt==1 or opt==2 or opt==3:
                            break
                        else:
                            print("Digite las opciones correctamente")
                    except:
                        print("No valido")
                listo=[]
                if opt==2:
                    print("Digite su cedula")
                    while True:
                        try:
                            id_profe=int(input())
                            if id_profe>=999999 and id_profe<10000000000:
                                break
                            else:
                                print("Rango de numero de identificacion(7-10)")
                        except:
                            print("No valido")
                    B1=0
                    C1=0
                    hh=0
                    for i in range(len(lista_id_profe)):
                        B1 += 1
                        if id_profe in lista_id_profe[i]:
                            idx=lista_id_profe[i].index(id_profe)
                            if any(lista_usuario_profesor[e][idx]!="" for e in range(6)):
                                print("Este profesor ya tiene una cuenta con un usuario creado")
                                C1 += 1
                                hh=1
                                break
                            else:
                                indice=lista_id_profe[i].index(id_profe)
                                cursos=i
                                if cursos_profes[cursos][indice] not in listo:
                                    print(f"Usuario creado para {cursos_profes[cursos][indice]}")
                                    listo.append(cursos_profes[cursos][indice])
                                for ll in range(len(lista_id_profe)):
                                    if id_profe in lista_id_profe[ll]:
                                        curso_señuelo=ll+6
                                        if curso_señuelo not in listo:
                                            listo.append(curso_señuelo)
                                            print(f"Curso {ll+6}")
                                            break
                                if lista_id_profe[cursos][indice] in id_profes_mate[cursos]:
                                    selec_compe=1
                                    print("Competencia: Matematicas")
                                if lista_id_profe[cursos][indice] in id_profes_espa[cursos]:
                                    selec_compe=2
                                    print("Competencia: Español")
                                if lista_id_profe[cursos][indice] in id_profes_reli[cursos]:
                                    selec_compe=3
                                    print("Competencia: Religion")
                                if lista_id_profe[cursos][indice] in id_profes_art[cursos]:
                                    selec_compe=2
                                    print("Competencia: Arte")
                                if lista_id_profe[cursos][indice] in id_profes_ing[cursos]:
                                    selec_compe=2
                                    print("Competencia: Ingles")
                                if lista_id_profe[cursos][indice] in id_profes_soc[cursos]:
                                    selec_compe=2
                                    print("Competencia: Sociales")
                        else:
                            C1 += 1
                    if hh==1:
                        continue
                    elif B1==C1:
                        print("Numero de documento no registrado ")
                        continue
                    else:
                        partes=cursos_profes[cursos][indice]
                        partes=partes.lower()
                        partes=partes.split()
                        usuario=partes[0][0]+partes[1][0]+partes[2]
                        while usuario in todos_usuarios:
                            extra = random.choice(caracteres_especiales)
                            usuario = usuario + extra
                        todos_usuarios.append(usuario)
                        lista_usuario_profesor[cursos][indice]=usuario
                        contraseñas_generadas = set()

                        longitud = 8
                        contraseña_unica = ""

                        while True:

                            mayus = random.choice(string.ascii_uppercase)
                            minus = random.choice(string.ascii_lowercase)
                            numero = random.choice(string.digits)
                            simbolo = random.choice("!@#$%^&*()-_=+?")
                            todos = string.ascii_letters + string.digits + "!@#$%^&*()-_=+?"
                            restantes = [random.choice(todos) for _ in range(longitud - 4)]
                            lista = [mayus, minus, numero, simbolo] + restantes
                            random.shuffle(lista)
                            contraseña = "".join(lista)
                            
                            if contraseña not in contraseñas_generadas:
                                contraseñas_generadas.add(contraseña)
                                contraseña_unica = contraseña
                                break
                        lista_contraseña_profesor[cursos][indice]=contraseña_unica
                        if usuario not in listo and contraseña_unica not in listo:
                            print(f"Su usuario es {usuario}")
                            print(f"Su contraseña es {contraseña_unica}")
                            listo.append(usuario)
                            lista.append(contraseña_unica)

                elif opt==1:
                    bloqueado=3
                    profesor=input("Digite su usuario: ")
                    while bloqueado!=0:
                        
                        if profesor=="":
                            print("No digito nada")
                            gg=1
                            break
                        for i in range(len(lista_usuario_profesor)):
                            no_sabe += 1
                            if profesor in lista_usuario_profesor[i] and profesor not in lista_profesores_bloqueados:
                                indice=lista_usuario_profesor[i].index(profesor)
                                id_profe=lista_id_profe[i][indice]
                                contraseña_profe=input("Digite su contraseña: ")
                        
                        
                                if lista_contraseña_profesor[i][indice]==contraseña_profe:
                                    cursos=i
                                    hola=cursos_profes[cursos][indice]
                                    bloqueado=0
                                    pasar=False
                                    break
                                else:
                                    print("Contraseña incorrecta")
                                    bloqueado=bloqueado-1
                                    print(f"Le quedan {bloqueado} intentos")
                                    if bloqueado==0:
                                        lista_profesores_bloqueados.append(profesor)
                                        print(f"El usuario {profesor} fue bloqueado por exceder el limite de intentos")
                                        xxx=1
                                    break
                            elif profesor in lista_profesores_bloqueados:
                                print("Este usuario esta bloqueado, consulte con el coordinador para que lo desbloquee")
                                bloqueado=0
                                xxx=1
                                break
                            else:
                                no_esta += 1
                        if no_sabe==no_esta:
                            print("Usuario no encontrado")
                            xxx=1
                            break
                    if xxx==1:
                        break
                    if gg==1:
                        break
                    print(f"Bienvenido {hola}")
                    for ll in range(len(lista_id_profe)):
                        if id_profe in lista_id_profe[ll]:
                            print(f"Curso {ll+6}")
                    abierto=True
                    while abierto:
                        print("///////Menu de Profesor///////")
                        print("Que actividad desea realizar")
                        print("1)Registrar una nota de un estudiante")
                        print("2)Cambiar la nota de un estudiante")
                        print("3)Recibir el informe de un curso")
                        print("4)Cerrar sesion")
                        while True:
                            try:
                                opcion_profe=int(input())
                                if opcion_profe==1 or opcion_profe==2 or opcion_profe==3 or opcion_profe==4:
                                    break
                                else:
                                    print("No valido")
                            except:
                                print("no valido")
                        if opcion_profe==1:
                            selec_compe1=0
                            selec_compe2=0
                            selec_compe3=0
                            selec_compe4=0
                            selec_compe5=0
                            selec_compe6=0
                            yy=0
                            for ll in range(len(lista_id_profe)):
                                if id_profe in lista_id_profe[ll]:
                                    print(f"Curso: {ll+6}")
                                    yy += 1
                            if yy>1:
                                print("Digite el curso en el que desea poner las notas")
                                while True:
                                    try:
                                        cursos=int(input())
                                        cursos=cursos-6
                                        if id_profe in lista_id_profe[cursos]:
                                            break
                                        else:
                                            print("Ese curso no se le asigno, digite uno de sus cursos correctamente")
                                    except:
                                        print("No valido")
                            if not cursos_estudiantes[cursos]:
                                print("No hay estudiantes en este curso")
                                continue
                            if id_profe in id_profes_mate[cursos]:
                                selec_compe1=1
                            if id_profe in id_profes_espa[cursos]:
                                selec_compe2=2
                            if id_profe in id_profes_reli[cursos]:
                                selec_compe3=3
                            if id_profe in id_profes_art[cursos]:
                                selec_compe4=4
                            if id_profe in id_profes_ing[cursos]:
                                selec_compe5=5
                            if id_profe in id_profes_soc[cursos]:
                                selec_compe6=6
                            if selec_compe1==1 and any(x==0 for x in matematicas[cursos]):
                                contador=sum(1 for x in matematicas[cursos] if isinstance(x,list))
                                for i in range(contador,len(cursos_estudiantes[cursos])):
                                    indice=i
                                    notas=[]
                                    print(f"Digite las notas del estudiante {cursos_estudiantes[cursos][i]} en matematicas")
                                    for e in range(3):
                                        while True:
                                            try:
                                                nota=float(input(f"Digite la nota {e+1}: "))
                                                if nota>=0 and nota<=10:
                                                    break
                                                else:
                                                    print("Rango de notas invalido (0-10)")
                                            except:
                                                print("No valido")
                                        notas.append(nota)
                                    promedio=(notas[0]+notas[1]+notas[2])/3
                                    prom_mate[cursos][indice]=(promedio)
                                    matematicas[cursos][indice]=(notas)
                                    if promedio>=7:
                                        gano_perdio_mate[cursos][indice]=("Gano la asignatura")
                                    else:
                                        gano_perdio_mate[cursos][indice]=("Perdio la asignatura")
                                    print("Notas guardas correctamente")
                                    print("Desea dejarle un comentario al estudiante")
                                    print("1)Si")
                                    print("2)No")
                                    while True:
                                        try:
                                            opt=int(input())
                                            if opt==1 or opt==2:
                                                break
                                            else:
                                                print("No valido")
                                        except:
                                            print("No valido")
                                    if opt==1:
                                        comentario=input("Escriba el comentario: ")
                                    else:
                                        comentario="Sin comentario"
                                    coment_mate[cursos][indice]=(comentario)
                            elif all(x!=0 for x in matematicas[cursos]):
                                print(f"Ya se digitaron las notas de matematicas en el curso {cursos+6}")
                            if selec_compe2==2 and any(x==0 for x in español[cursos]):
                                contador=sum(1 for x in español[cursos] if isinstance(x,list))
                                for i in range(contador,len(cursos_estudiantes[cursos])):
                                    notas=[]
                                    indice=i
                                    print(f"Digite las notas del estudiante {cursos_estudiantes[cursos][i]} en español")
                                    for e in range(3):
                                        while True:
                                            try:
                                                nota=float(input(f"Digite la nota {e+1}: "))
                                                if nota>=0 and nota<=10:
                                                    break
                                                else:
                                                    print("Rango de notas invalido (0-10)")
                                            except:
                                                print("No valido")
                                        notas.append(nota)
                                    promedio=(notas[0]+notas[1]+notas[2])/3
                                    prom_espa[cursos][indice]=(promedio)
                                    español[cursos][indice]=(notas)
                                    if promedio>=7:
                                        gano_perdio_espa[cursos][indice]=("Gano la asignatura")
                                    else:
                                        gano_perdio_espa[cursos][indice]=("Perdio la asignatura")
                                    print("Notas guardas correctamente")
                                    print("Desea dejarle un comentario al estudiante")
                                    print("1)Si")
                                    print("2)No")
                                    while True:
                                        try:
                                            opt=int(input())
                                            if opt==1 or opt==2:
                                                break
                                            else:
                                                print("No valido")
                                        except:
                                            print("No valido")
                                    if opt==1:
                                        comentario=input("Escriba el comentario: ")
                                    else:
                                        comentario="Sin comentario"
                                    coment_espa[cursos][indice]=(comentario)
                            elif all(x!=0 for x in español[cursos]):
                                print(f"Ya se digitaron las notas de español en el curso {cursos+6}")
                            if selec_compe3==3 and any(x==0 for x in religion[cursos]):
                                contador=sum(1 for x in religion[cursos] if isinstance(x,list))
                                for i in range(contador,len(cursos_estudiantes[cursos])):
                                    notas=[]
                                    indice=i
                                    print(f"Digite las notas del estudiante {cursos_estudiantes[cursos][i]} en religion")
                                    for e in range(3):
                                        while True:
                                            try:
                                                nota=float(input(f"Digite la nota {e+1}: "))
                                                if nota>=0 and nota<=10:
                                                    break
                                                else:
                                                    print("Rango de notas invalido (0-10)")
                                            except:
                                                print("No valido")
                                        notas.append(nota)
                                    promedio=(notas[0]+notas[1]+notas[2])/3
                                    prom_reli[cursos][indice]=(promedio)
                                    religion[cursos][indice]=(notas)
                                    if promedio>=7:
                                        gano_perdio_reli[cursos][indice]=("Gano la asignatura")
                                    else:
                                        gano_perdio_reli[cursos][indice]=("Perdio la asignatura")
                                    print("Notas guardas correctamente")
                                    print("Desea dejarle un comentario al estudiante")
                                    print("1)Si")
                                    print("2)No")
                                    while True:
                                        try:
                                            opt=int(input())
                                            if opt==1 or opt==2:
                                                break
                                            else:
                                                print("No valido")
                                        except:
                                            print("No valido")
                                    if opt==1:
                                        comentario=input("Escriba el comentario: ")
                                    else:
                                        comentario="Sin comentario"
                                    coment_reli[cursos][indice]=comentario
                            elif all(x!=0 for x in religion[cursos]):
                                print(f"Ya se digitaron las notas de religion en el curso {cursos+6}")
                            if selec_compe4==4 and any(x==0 for x in arte[cursos]):
                                contador=sum(1 for x in arte[cursos] if isinstance(x,list))
                                for i in range(contador,len(cursos_estudiantes[cursos])):
                                    notas=[]
                                    indice=i
                                    print(f"Digite las notas del estudiante {cursos_estudiantes[cursos][i]} en arte")
                                    for e in range(3):
                                        while True:
                                            try:
                                                nota=float(input(f"Digite la nota {e+1}: "))
                                                if nota>=0 and nota<=10:
                                                    break
                                                else:
                                                    print("Rango de notas invalido (0-10)")
                                            except:
                                                print("No valido")
                                        notas.append(nota)
                                    promedio=(notas[0]+notas[1]+notas[2])/3
                                    prom_art[cursos][indice]=(promedio)
                                    arte[cursos][indice]=(notas)
                                    if promedio>=7:
                                        gano_perdio_art[cursos][indice]=("Gano la asignatura")
                                    else:
                                        gano_perdio_art[cursos][indice]=("Perdio la asignatura")
                                    print("Notas guardas correctamente")
                                    print("Desea dejarle un comentario al estudiante")
                                    print("1)Si")
                                    print("2)No")
                                    while True:
                                        try:
                                            opt=int(input())
                                            if opt==1 or opt==2:
                                                break
                                            else:
                                                print("No valido")
                                        except:
                                            print("No valido")
                                    if opt==1:
                                        comentario=input("Escriba el comentario: ")
                                    else:
                                        comentario="Sin comentario"
                                    coment_art[cursos][indice]=(comentario)
                            elif all(x!=0 for x in arte[cursos]):
                                print(f"Ya se digitaron las notas de arte en el curso {cursos+6}")
                            if selec_compe5==5 and any(x==0 for x in ingles[cursos]):
                                contador=sum(1 for x in ingles[cursos] if isinstance(x,list))
                                for i in range(contador,len(cursos_estudiantes[cursos])):
                                    notas=[]
                                    indice=i
                                    print(f"Digite las notas del estudiante {cursos_estudiantes[cursos][i]} en ingles")
                                    for e in range(3):
                                        while True:
                                            try:
                                                nota=float(input(f"Digite la nota {e+1}: "))
                                                if nota>=0 and nota<=10:
                                                    break
                                                else:
                                                    print("Rango de notas invalido (0-10)")
                                            except:
                                                print("No valido")
                                        notas.append(nota)
                                    promedio=(notas[0]+notas[1]+notas[2])/3
                                    prom_ing[cursos][indice]=(promedio)
                                    ingles[cursos][indice]=(notas)
                                    if promedio>=7:
                                        gano_perdio_ing[cursos][indice]=("Gano la asignatura")
                                    else:
                                        gano_perdio_ing[cursos][indice]=("Perdio la asignatura")
                                    print("Notas guardas correctamente")
                                    print("Desea dejarle un comentario al estudiante")
                                    print("1)Si")
                                    print("2)No")
                                    while True:
                                        try:
                                            opt=int(input())
                                            if opt==1 or opt==2:
                                                break
                                            else:
                                                print("No valido")
                                        except:
                                            print("No valido")
                                    if opt==1:
                                        comentario=input("Escriba el comentario: ")
                                    else:
                                        comentario="Sin comentario"
                                    coment_ing[cursos][indice]=(comentario)
                            elif all(x!=0 for x in ingles[cursos]):
                                print(f"Ya se digitaron las notas de ingles en el curso {cursos+6}")
                            if selec_compe6==6 and any(x==0 for x in sociales[cursos]):
                                contador=sum(1 for x in sociales[cursos] if isinstance(x,list))
                                for i in range(contador,len(cursos_estudiantes[cursos])):
                                    notas=[]
                                    indice=i
                                    print(f"Digite las notas del estudiante {cursos_estudiantes[cursos][i]} en sociales")
                                    for e in range(3):
                                        while True:
                                            try:
                                                nota=float(input(f"Digite la nota {e+1}: "))
                                                if nota>=0 and nota<=10:
                                                    break
                                                else:
                                                    print("Rango de notas invalido (0-10)")
                                            except:
                                                print("No valido")
                                        notas.append(nota)
                                    promedio=(notas[0]+notas[1]+notas[2])/3
                                    prom_soc[cursos][indice]=(promedio)
                                    sociales[cursos][indice]=(notas)
                                    if promedio>=7:
                                        gano_perdio_soc[cursos][indice]=("Gano la asignatura")
                                    else:
                                        gano_perdio_soc[cursos][indice]=("Perdio la asignatura")
                                    print("Notas guardas correctamente")
                                    print("Desea dejarle un comentario al estudiante")
                                    print("1)Si")
                                    print("2)No")
                                    while True:
                                        try:
                                            opt=int(input())
                                            if opt==1 or opt==2:
                                                break
                                            else:
                                                print("No valido")
                                        except:
                                            print("No valido")
                                    if opt==1:
                                        comentario=input("Escriba el comentario: ")
                                    else:
                                        comentario="Sin comentario"
                                    coment_soc[cursos][indice]=(comentario)
                            elif all(x!=0 for x in sociales[cursos]):
                                print(f"Ya se digitaron las notas de sociales en el curso {cursos+6}")
                        elif opcion_profe==2:
                            for ll in range(len(lista_id_profe)):
                                if id_profe in lista_id_profe[ll]:
                                    print(f"Curso: {ll+6}")
                                    yy += 1
                            verdadero=True
                            while verdadero:
                                if yy>1:
                                    print("Digite el curso en el que desea poner las notas")
                                    while True:
                                        try:
                                            cursos=int(input())
                                            cursos=cursos-6
                                            if id_profe in lista_id_profe[cursos]:
                                                verdadero=False
                                                break
                                            else:
                                                print("Ese curso no se le asigno, digite uno de sus cursos correctamente")
                                        except:
                                            print("No valido")
                            if not cursos_estudiantes[cursos]:
                                print("No hay estudiantes en el curso que se le fue asignado")
                                while True:
                                    x=input("Digite (x) para continuar: ")
                                    if x=="x" or x=="X":
                                        break
                                    else:
                                        print("!!!!!!!!!!")
                                continue
                            pasa=0
                            continuar=True
                            selec_compe=0
                            if id_profe in id_profes_mate[cursos] and continuar:
                                print("Desea cambiar alguna nota de matematicas")
                                print("1)Cambiar")
                                print("2)No cambiar")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            pasa += 1
                                            break
                                        else:
                                            print("Digite las opciones correctamente")
                                    except:
                                        print("No valido")
                                if opt==1:
                                    selec_compe=1
                                    continuar=False
                            if id_profe in id_profes_espa[cursos] and continuar:
                                print("Desea cambiar alguna nota de español")
                                print("1)Cambiar")
                                print("2)No cambiar")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            pasa += 1
                                            break
                                        else:
                                            print("Digite las opciones correctamente")
                                    except:
                                        print("No valido")
                                if opt==1:
                                    selec_compe=2
                                    continuar=False
                            if id_profe in id_profes_reli[cursos] and continuar:
                                print("Desea cambiar alguna nota de religion")
                                print("1)Cambiar")
                                print("2)No cambiar")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            pasa += 1
                                            break
                                        else:
                                            print("Digite las opciones correctamente")
                                    except:
                                        print("No valido")
                                if opt==1:
                                    selec_compe=3
                                    continuar=False
                            if id_profe in id_profes_art[cursos] and continuar:
                                print("Desea cambiar alguna nota de arte")
                                print("1)Cambiar")
                                print("2)No cambiar")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            pasa += 1
                                            break
                                        else:
                                            print("Digite las opciones correctamente")
                                    except:
                                        print("No valido")
                                if opt==1:
                                    selec_compe=4
                                    continuar=False
                            if id_profe in id_profes_ing[cursos] and continuar:
                                print("Desea cambiar alguna nota de ingles")
                                print("1)Cambiar")
                                print("2)No cambiar")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            pasa += 1
                                            break
                                        else:
                                            print("Digite las opciones correctamente")
                                    except:
                                        print("No valido")
                                if opt==1:
                                    selec_compe=5
                                    continuar=False
                            if id_profe in id_profes_soc[cursos] and continuar:
                                print("Desea cambiar alguna nota de sociales")
                                print("1)Cambiar")
                                print("2)No cambiar")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            pasa += 1
                                            break
                                        else:
                                            print("Digite las opciones correctamente")
                                    except:
                                        print("No valido")
                                if opt==1:
                                    selec_compe=6
                                    continuar=False
                            if selec_compe==1:
                                if any(x==0 for x in matematicas[cursos]):
                                    print("Debe digitar todas las notas en matematicas")
                                    continue
                                while True:
                                    d=0
                                    print("Digite el numero del estudiante al que le modificara las notas")
                                    for i in cursos_estudiantes[cursos]:
                                        d += 1
                                        print(f"{d}){i}")
                                    while True:
                                        try:
                                            selec_est=int(input())
                                            if selec_est>0 and selec_est<=d:
                                                selec_est=selec_est-1
                                                break
                                            else:
                                                print("Opcion de estudiante no valida")
                                        except:
                                            print("No valido")
                                    while True:
                                        print(f"notas de matematicas de {cursos_estudiantes[cursos][selec_est]}")
                                        print(f"Nota 1){matematicas[cursos][selec_est][0]}")
                                        print(f"Nota 2){matematicas[cursos][selec_est][1]}")
                                        print(f"Nota 3){matematicas[cursos][selec_est][2]}")
                                        print("Digite el numero de la nota que desea cambiar")
                                        while True:
                                            try:
                                                eliminar_nota=int(input())
                                                if eliminar_nota>=1 and eliminar_nota<=3:
                                                    eliminar_nota=eliminar_nota-1
                                                    break
                                                else:
                                                    print("No valido")
                                            except:
                                                print("No valido")
                                        while True:
                                            try:
                                                cambiar_nota=float(input("Digite la nota por la que la va a reemplazar"))
                                                if cambiar_nota>=0 and cambiar_nota<=10:
                                                    break
                                                else:
                                                    print("Rango de nota no valido (0-10)")
                                            except:
                                                print("No valido")
                                        print("Desea dejar un comentario")
                                        print("1)Si")
                                        print("2)No")
                                        while True:
                                            try:
                                                opt=int(input())
                                                if opt==1 or opt==2:
                                                    break
                                                else:
                                                    print("No valido")
                                            except:
                                                print("No valido")
                                        if opt==1:
                                            while True:
                                                comentario=input()
                                                if comentario!="":
                                                    coment_mate[cursos][selec_est]=comentario
                                                    break
                                                else:
                                                    print("Escriba cualquier comentario para continuar")
                                        else:
                                            coment_mate[cursos][selec_est]="Sin comentario"
                                        matematicas[cursos][selec_est][eliminar_nota]=cambiar_nota
                                        promedio=(matematicas[cursos][selec_est][0]+matematicas[cursos][selec_est][1]+matematicas[cursos][selec_est][2])/3
                                        prom_mate[cursos][selec_est]=promedio
                                        if promedio>=7:
                                            gano_perdio_mate[cursos][selec_est]=("Gano la asignatura")
                                        else:
                                            gano_perdio_mate[cursos][selec_est]=("Perdio la asignatura")
                                        print("Nota cambiada perfectamente")
                                        print("Desea cambiar otra nota al estudiante")
                                        print("1)Continuar")
                                        print("2)Finalizar")
                                        while True:
                                            try:
                                                elegir=int(input())
                                                if elegir==1 or elegir==2:
                                                    break
                                                else:
                                                    print("No valido")
                                            except:
                                                print("No valido")
                                        if elegir==2:
                                            break
                                    print("Desea actualizar las notas de matematicas a otro estudiante")
                                    print("1)Continuar")
                                    print("2)Finalizar")
                                    while True:
                                        try:
                                            salir=int(input())
                                            if salir==1 or salir==2:
                                                break
                                            else:
                                                print("No valido")
                                        except:
                                            print("No valido")
                                    if salir==2:
                                        break
    #-----------------------------------------------------------------------------------------------------
                            elif selec_compe==2:
                                if any(x==0 for x in español[cursos]):
                                    print("Debe digitar todas las notas en español")
                                    continue
                                while True:
                                    d=0
                                    print("Digite el numero del estudiante al que le modificara las notas")
                                    for i in cursos_estudiantes[cursos]:
                                        d += 1
                                        print(f"{d}){i}")
                                    while True:
                                        try:
                                            selec_est=int(input())
                                            if selec_est>0 and selec_est<=d:
                                                selec_est=selec_est-1
                                                break
                                            else:
                                                print("Opcion de estudiante no valida")
                                        except:
                                            print("No valido")
                                    while True:
                                        print(f"notas de español de {cursos_estudiantes[cursos][selec_est]}")
                                        print(f"Nota 1){español[cursos][selec_est][0]}")
                                        print(f"Nota 2){español[cursos][selec_est][1]}")
                                        print(f"Nota 3){español[cursos][selec_est][2]}")
                                        print("Digite el numero de la nota que desea cambiar")
                                        while True:
                                            try:
                                                eliminar_nota=int(input())
                                                if eliminar_nota>=1 and eliminar_nota<=3:
                                                    eliminar_nota=eliminar_nota-1
                                                    break
                                                else:
                                                    print("No valido")
                                            except:
                                                print("No valido")
                                        while True:
                                            try:
                                                cambiar_nota=float(input("Digite la nota por la que la va a reemplazar"))
                                                if cambiar_nota>=0 and cambiar_nota<=10:
                                                    break
                                                else:
                                                    print("Rango de nota no valido (0-10)")
                                            except:
                                                print("No valido")
                                        print("Desea dejar un comentario")
                                        print("1)Si")
                                        print("2)No")
                                        while True:
                                            try:
                                                opt=int(input())
                                                if opt==1 or opt==2:
                                                    break
                                                else:
                                                    print("No valido")
                                            except:
                                                print("No valido")
                                        if opt==1:
                                            while True:
                                                comentario=input()
                                                if comentario!="":
                                                    coment_espa[cursos][selec_est]=comentario
                                                    break
                                                else:
                                                    print("Escriba cualquier comentario para continuar")
                                        else:
                                            coment_espa[cursos][selec_est]="Sin comentario"
                                        español[cursos][selec_est][eliminar_nota]=cambiar_nota
                                        promedio=(español[cursos][selec_est][0]+español[cursos][selec_est][1]+español[cursos][selec_est][2])/3
                                        prom_espa[cursos][selec_est]=promedio
                                        if promedio>=7:
                                            gano_perdio_espa[cursos][selec_est]=("Gano la asignatura")
                                        else:
                                            gano_perdio_espa[cursos][selec_est]=("Perdio la asignatura")
                                        print("Nota cambiada perfectamente")
                                        print("Desea cambiar otra nota al estudiante")
                                        print("1)Continuar")
                                        print("2)Finalizar")
                                        while True:
                                            try:
                                                elegir=int(input())
                                                if elegir==1 or elegir==2:
                                                    break
                                                else:
                                                    print("No valido")
                                            except:
                                                print("No valido")
                                        if elegir==2:
                                            break
                                    print("Desea actualizar las notas de Español a otro estudiante")
                                    print("1)Continuar")
                                    print("2)Finalizar")
                                    while True:
                                        try:
                                            salir=int(input())
                                            if salir==1 or salir==2:
                                                break
                                            else:
                                                print("No valido")
                                        except:
                                            print("No valido")
                                    if salir==2:
                                        break
    #-----------------------------------------------------------------------------------------------------
                            elif selec_compe==3:
                                if any(x==0 for x in religion[cursos]):
                                    print("Debe digitar todas las notas en religion")
                                    continue
                                while True:
                                    d=0
                                    print("Digite el numero del estudiante al que le modificara las notas")
                                    for i in cursos_estudiantes[cursos]:
                                        d += 1
                                        print(f"{d}){i}")
                                    while True:
                                        try:
                                            selec_est=int(input())
                                            if selec_est>0 and selec_est<=d:
                                                selec_est=selec_est-1
                                                break
                                            else:
                                                print("Opcion de estudiante no valida")
                                        except:
                                            print("No valido")
                                    while True:
                                        print(f"notas de religion de {cursos_estudiantes[cursos][selec_est]}")
                                        print(f"Nota 1){religion[cursos][selec_est][0]}")
                                        print(f"Nota 2){religion[cursos][selec_est][1]}")
                                        print(f"Nota 3){religion[cursos][selec_est][2]}")
                                        print("Digite el numero de la nota que desea cambiar")
                                        while True:
                                            try:
                                                eliminar_nota=int(input())
                                                if eliminar_nota>=1 and eliminar_nota<=3:
                                                    eliminar_nota=eliminar_nota-1
                                                    break
                                                else:
                                                    print("No valido")
                                            except:
                                                print("No valido")
                                        while True:
                                            try:
                                                cambiar_nota=float(input("Digite la nota por la que la va a reemplazar"))
                                                if cambiar_nota>=0 and cambiar_nota<=10:
                                                    break
                                                else:
                                                    print("Rango de nota no valido (0-10)")
                                            except:
                                                print("No valido")
                                        print("Desea dejar un comentario")
                                        print("1)Si")
                                        print("2)No")
                                        while True:
                                            try:
                                                opt=int(input())
                                                if opt==1 or opt==2:
                                                    break
                                                else:
                                                    print("No valido")
                                            except:
                                                print("No valido")
                                        if opt==1:
                                            while True:
                                                comentario=input()
                                                if comentario!="":
                                                    coment_reli[cursos][selec_est]=comentario
                                                    break
                                                else:
                                                    print("Escriba cualquier comentario para continuar")
                                        else:
                                            coment_reli[cursos][selec_est]="Sin comentario"
                                        religion[cursos][selec_est][eliminar_nota]=cambiar_nota
                                        promedio=(religion[cursos][selec_est][0]+religion[cursos][selec_est][1]+religion[cursos][selec_est][2])/3
                                        prom_reli[cursos][selec_est]=promedio
                                        if promedio>=7:
                                            gano_perdio_reli[cursos][selec_est]=("Gano la asignatura")
                                        else:
                                            gano_perdio_reli[cursos][selec_est]=("Perdio la asignatura")
                                        print("Nota cambiada perfectamente")
                                        print("Desea cambiar otra nota al estudiante")
                                        print("1)Continuar")
                                        print("2)Finalizar")
                                        while True:
                                            try:
                                                elegir=int(input())
                                                if elegir==1 or elegir==2:
                                                    break
                                                else:
                                                    print("No valido")
                                            except:
                                                print("No valido")
                                        if elegir==2:
                                            break
                                    print("Desea actualizar las notas de Religion a otro estudiante")
                                    print("1)Continuar")
                                    print("2)Finalizar")
                                    while True:
                                        try:
                                            salir=int(input())
                                            if salir==1 or salir==2:
                                                break
                                            else:
                                                print("No valido")
                                        except:
                                            print("No valido")
                                    if salir==2:
                                        break
    #-----------------------------------------------------------------------------------------------------
                            elif selec_compe==4:
                                if any(x==0 for x in arte[cursos]):
                                    print("Debe haber digitado todas las notas en arte")
                                    continue
                                while True:
                                    d=0
                                    print("Digite el numero del estudiante al que le modificara las notas")
                                    for i in cursos_estudiantes[cursos]:
                                        d += 1
                                        print(f"{d}){i}")
                                    while True:
                                        try:
                                            selec_est=int(input())
                                            if selec_est>0 and selec_est<=d:
                                                selec_est=selec_est-1
                                                break
                                            else:
                                                print("Opcion de estudiante no valida")
                                        except:
                                            print("No valido")
                                    while True:
                                        print(f"notas de arte de {cursos_estudiantes[cursos][selec_est]}")
                                        print(f"Nota 1){arte[cursos][selec_est][0]}")
                                        print(f"Nota 2){arte[cursos][selec_est][1]}")
                                        print(f"Nota 3){arte[cursos][selec_est][2]}")
                                        print("Digite el numero de la nota que desea cambiar")
                                        while True:
                                            try:
                                                eliminar_nota=int(input())
                                                if eliminar_nota>=1 and eliminar_nota<=3:
                                                    eliminar_nota=eliminar_nota-1
                                                    break
                                                else:
                                                    print("No valido")
                                            except:
                                                print("No valido")
                                        while True:
                                            try:
                                                cambiar_nota=float(input("Digite la nota por la que la va a reemplazar"))
                                                if cambiar_nota>=0 and cambiar_nota<=10:
                                                    break
                                                else:
                                                    print("Rango de nota no valido (0-10)")
                                            except:
                                                print("No valido")
                                        print("Desea dejar un comentario")
                                        print("1)Si")
                                        print("2)No")
                                        while True:
                                            try:
                                                opt=int(input())
                                                if opt==1 or opt==2:
                                                    break
                                                else:
                                                    print("No valido")
                                            except:
                                                print("No valido")
                                        if opt==1:
                                            while True:
                                                comentario=input()
                                                if comentario!="":
                                                    coment_art[cursos][selec_est]=comentario
                                                    break
                                                else:
                                                    print("Escriba cualquier comentario para continuar")
                                        else:
                                            coment_art[cursos][selec_est]="Sin comentario"
                                        arte[cursos][selec_est][eliminar_nota]=cambiar_nota
                                        promedio=(arte[cursos][selec_est][0]+arte[cursos][selec_est][1]+arte[cursos][selec_est][2])/3
                                        prom_art[cursos][selec_est]=promedio
                                        if promedio>=7:
                                            gano_perdio_art[cursos][selec_est]=("Gano la asignatura")
                                        else:
                                            gano_perdio_art[cursos][selec_est]=("Perdio la asignatura")
                                        print("Nota cambiada perfectamente")
                                        print("Desea cambiar otra nota al estudiante")
                                        print("1)Continuar")
                                        print("2)Finalizar")
                                        while True:
                                            try:
                                                elegir=int(input())
                                                if elegir==1 or elegir==2:
                                                    break
                                                else:
                                                    print("No valido")
                                            except:
                                                print("No valido")
                                        if elegir==2:
                                            break
                                    print("Desea actualizar las notas de Arte a otro estudiante")
                                    print("1)Continuar")
                                    print("2)Finalizar")
                                    while True:
                                        try:
                                            salir=int(input())
                                            if salir==1 or salir==2:
                                                break
                                            else:
                                                print("No valido")
                                        except:
                                            print("No valido")
                                    if salir==2:
                                        break
    #-----------------------------------------------------------------------------------------------------
                            elif selec_compe==5:
                                if any(x==0 for x in ingles[cursos]):
                                    print("Debe digitar todas las notas en ingles")
                                    continue
                                while True:
                                    d=0
                                    print("Digite el numero del estudiante al que le modificara las notas")
                                    for i in cursos_estudiantes[cursos]:
                                        d += 1
                                        print(f"{d}){i}")
                                    while True:
                                        try:
                                            selec_est=int(input())
                                            if selec_est>0 and selec_est<=d:
                                                selec_est=selec_est-1
                                                break
                                            else:
                                                print("Opcion de estudiante no valida")
                                        except:
                                            print("No valido")
                                    while True:
                                        print(f"notas de ingles de {cursos_estudiantes[cursos][selec_est]}")
                                        print(f"Nota 1){ingles[cursos][selec_est][0]}")
                                        print(f"Nota 2){ingles[cursos][selec_est][1]}")
                                        print(f"Nota 3){ingles[cursos][selec_est][2]}")
                                        print("Digite el numero de la nota que desea cambiar")
                                        while True:
                                            try:
                                                eliminar_nota=int(input())
                                                if eliminar_nota>=1 and eliminar_nota<=3:
                                                    eliminar_nota=eliminar_nota-1
                                                    break
                                                else:
                                                    print("No valido")
                                            except:
                                                print("No valido")
                                        while True:
                                            try:
                                                cambiar_nota=float(input("Digite la nota por la que la va a reemplazar"))
                                                if cambiar_nota>=0 and cambiar_nota<=10:
                                                    break
                                                else:
                                                    print("Rango de nota no valido (0-10)")
                                            except:
                                                print("No valido")
                                        print("Desea dejar un comentario")
                                        print("1)Si")
                                        print("2)No")
                                        while True:
                                            try:
                                                opt=int(input())
                                                if opt==1 or opt==2:
                                                    break
                                                else:
                                                    print("No valido")
                                            except:
                                                print("No valido")
                                        if opt==1:
                                            comentario=input()
                                            while True:
                                                if comentario!="":
                                                    coment_ing[cursos][selec_est]=comentario
                                                    break
                                                else:
                                                    print("Escriba cualquier comentario para continuar")
                                        else:
                                            coment_ing[cursos][selec_est]="Sin comentario"
                                        ingles[cursos][selec_est][eliminar_nota]=cambiar_nota
                                        promedio=(ingles[cursos][selec_est][0]+ingles[cursos][selec_est][1]+ingles[cursos][selec_est][2])/3
                                        prom_ing[cursos][selec_est]=promedio
                                        if promedio>=7:
                                            gano_perdio_ing[cursos][selec_est]=("Gano la asignatura")
                                        else:
                                            gano_perdio_ing[cursos][selec_est]=("Perdio la asignatura")
                                        print("Nota cambiada perfectamente")
                                        print("Desea cambiar otra nota al estudiante")
                                        print("1)Continuar")
                                        print("2)Finalizar")
                                        while True:
                                            try:
                                                elegir=int(input())
                                                if elegir==1 or elegir==2:
                                                    break
                                                else:
                                                    print("No valido")
                                            except:
                                                print("No valido")
                                        if elegir==2:
                                            break
                                    print("Desea actualizar las notas de Ingles a otro estudiante")
                                    print("1)Continuar")
                                    print("2)Finalizar")
                                    while True:
                                        try:
                                            salir=int(input())
                                            if salir==1 or salir==2:
                                                break
                                            else:
                                                print("No valido")
                                        except:
                                            print("No valido")
                                    if salir==2:
                                        break
    #-----------------------------------------------------------------------------------------------------
                            elif selec_compe==6:
                                if any(x==0 for x in sociales[cursos]):
                                    print("Debe haber digitado todas las notas en sociales")
                                while True:
                                    d=0
                                    print("Digite el numero del estudiante al que le modificara las notas")
                                    for i in cursos_estudiantes[cursos]:
                                        d += 1
                                        print(f"{d}){i}")
                                    while True:
                                        try:
                                            selec_est=int(input())
                                            if selec_est>0 and selec_est<=d:
                                                selec_est=selec_est-1
                                                break
                                            else:
                                                print("Opcion de estudiante no valida")
                                        except:
                                            print("No valido")
                                    while True:
                                        print(f"notas de sociales de {cursos_estudiantes[cursos][selec_est]}")
                                        print(f"Nota 1){sociales[cursos][selec_est][0]}")
                                        print(f"Nota 2){sociales[cursos][selec_est][1]}")
                                        print(f"Nota 3){sociales[cursos][selec_est][2]}")
                                        print("Digite el numero de la nota que desea cambiar")
                                        while True:
                                            try:
                                                eliminar_nota=int(input())
                                                if eliminar_nota>=1 and eliminar_nota<=3:
                                                    eliminar_nota=eliminar_nota-1
                                                    break
                                                else:
                                                    print("No valido")
                                            except:
                                                print("No valido")
                                        while True:
                                            try:
                                                cambiar_nota=float(input("Digite la nota por la que la va a reemplazar"))
                                                if cambiar_nota>=0 and cambiar_nota<=10:
                                                    break
                                                else:
                                                    print("Rango de nota no valido (0-10)")
                                            except:
                                                print("No valido")
                                        print("Desea dejar un comentario")
                                        print("1)Si")
                                        print("2)No")
                                        while True:
                                            try:
                                                opt=int(input())
                                                if opt==1 or opt==2:
                                                    break
                                                else:
                                                    print("No valido")
                                            except:
                                                print("No valido")
                                        if opt==1:
                                            while True:
                                                comentario=input()
                                                if comentario!="":
                                                    coment_soc[cursos][selec_est]=comentario
                                                    break
                                                else:
                                                    print("Escriba cualquier comentario para continuar")
                                        else:
                                            coment_soc[cursos][selec_est]="Sin comentario"
                                        sociales[cursos][selec_est][eliminar_nota]=cambiar_nota
                                        promedio=(sociales[cursos][selec_est][0]+sociales[cursos][selec_est][1]+sociales[cursos][selec_est][2])/3
                                        prom_soc[cursos][selec_est]=promedio
                                        if promedio>=7:
                                            gano_perdio_soc[cursos][selec_est]=("Gano la asignatura")
                                        else:
                                            gano_perdio_soc[cursos][selec_est]=("Perdio la asignatura")
                                        print("Nota cambiada perfectamente")
                                        print("Desea cambiar otra nota al estudiante")
                                        print("1)Continuar")
                                        print("2)Finalizar")
                                        while True:
                                            try:
                                                elegir=int(input())
                                                if elegir==1 or elegir==2:
                                                    break
                                                else:
                                                    print("No valido")
                                            except:
                                                print("No valido")
                                        if elegir==2:
                                            break
                                    print("Desea actualizar las notas de Sociales a otro estudiante")
                                    print("1)Continuar")
                                    print("2)Finalizar")
                                    while True:
                                        try:
                                            salir=int(input())
                                            if salir==1 or salir==2:
                                                break
                                            else:
                                                print("No valido")
                                        except:
                                            print("No valido")
                                    if salir==2:
                                        break
                            elif pasa>0:
                                print("No cambio ninguna nota")
                            else:
                                print("No se han digitado notas para poder actualizar")
                        elif opcion_profe==3:
#-----------------------VER INFORME DE ESTUDIANTES EN UN CURSO DE SU ASIGNATURA-------------------------------------------------
                            
                            yy=0
                            for ll in range(len(lista_id_profe)):
                                if id_profe in lista_id_profe[ll]:
                                    print(f"Curso: {ll+6}")
                                    yy += 1
                            if yy>1:
                                print("Digite el curso en el que desea ver las notas")
                                while True:
                                    try:
                                        cursos=int(input())
                                        cursos=cursos-6
                                        if id_profe in lista_id_profe[cursos]:
                                            break
                                        else:
                                            print("Ese curso no se le asigno, digite uno de sus cursos correctamente")
                                    except:
                                        print("No valido")
                            if not cursos_estudiantes[cursos]:
                                print("No hay estudiantes en este curso")
                                while True:
                                    x=input("Digite (x) para continuar: ")
                                    if x=="x" or x=="X":
                                        break
                                    else:
                                        print("!!!!!!!!!!")
                                continue
                            selec_compe=0
                            pasa=0
                            continuar=True
                            if id_profe in id_profes_mate[cursos] and continuar:
                                print("Desea ver el informe de matematicas")
                                print("1)Ver informe")
                                print("2)Continuar")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            pasa += 1
                                            break
                                        else:
                                            print("Digite las opciones correctamente")
                                    except:
                                        print("No valido")
                                if opt==1:
                                    selec_compe=1
                                    continuar=False
                            if id_profe in id_profes_espa[cursos] and continuar:
                                print("Desea ver el informe de español")
                                print("1)Ver informe")
                                print("2)Continuar")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            pasa += 1
                                            break
                                        else:
                                            print("Digite las opciones correctamente")
                                    except:
                                        print("No valido")
                                if opt==1:
                                    selec_compe=2
                                    continuar=False
                            if id_profe in id_profes_reli[cursos] and continuar:
                                print("Desea ver el informe de religion")
                                print("1)Ver informe")
                                print("2)Continuar")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            pasa += 1
                                            break
                                        else:
                                            print("Digite las opciones correctamente")
                                    except:
                                        print("No valido")
                                if opt==1:
                                    selec_compe=3
                                    continuar=False
                            if id_profe in id_profes_art[cursos] and continuar:
                                print("Desea ver el informe de arte")
                                print("1)Ver informe")
                                print("2)Continuar")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            pasa += 1
                                            break
                                        else:
                                            print("Digite las opciones correctamente")
                                    except:
                                        print("No valido")
                                if opt==1:
                                    selec_compe=4
                                    continuar=False
                            if id_profe in id_profes_ing[cursos] and continuar:
                                print("Desea ver el informe de ingles")
                                print("1)Ver informe")
                                print("2)Continuar")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            pasa += 1
                                            break
                                        else:
                                            print("Digite las opciones correctamente")
                                    except:
                                        print("No valido")
                                if opt==1:
                                    selec_compe=5
                                    continuar=False
                            if id_profe in id_profes_soc[cursos] and continuar:
                                print("Desea ver el informe de sociales")
                                print("1)Ver informe")
                                print("2)Continuar")
                                while True:
                                    try:
                                        opt=int(input())
                                        if opt==1 or opt==2:
                                            pasa += 1
                                            break
                                        else:
                                            print("Digite las opciones correctamente")
                                    except:
                                        print("No valido")
                                if opt==1:
                                    selec_compe=6
                                    continuar=False
                            contador_mate=sum(1 for x in matematicas[cursos] if isinstance(x,list))
                            contador_espa=sum(1 for x in español[cursos] if isinstance(x,list))
                            contador_reli=sum(1 for x in religion[cursos] if isinstance(x,list))
                            contador_art=sum(1 for x in arte[cursos] if isinstance(x,list))
                            contador_ing=sum(1 for x in ingles[cursos] if isinstance(x,list))
                            contador_soc=sum(1 for x in sociales[cursos] if isinstance(x,list))
                            if id_profe in id_profes_mate[cursos] and contador_mate==len(cursos_estudiantes[cursos])and selec_compe==1:
                                for h in range(len(cursos_estudiantes[cursos])):
                                    print(f"Nombre: {cursos_estudiantes[cursos][h]}")
                                    print(f"Nota 1: {matematicas[cursos][h][0]}")
                                    print(f"Nota 2: {matematicas[cursos][h][1]}")
                                    print(f"Nota 3: {matematicas[cursos][h][2]}")
                                    print(f"Promedio: {prom_mate[cursos][h]}")
                                    print(f"Estado de la asignatura: {gano_perdio_mate[cursos][h]}")
                            elif id_profe in id_profes_espa[cursos] and contador_espa==len(cursos_estudiantes[cursos]) and selec_compe==2:
                                for h in range(len(cursos_estudiantes[cursos])):
                                    print(f"Nombre: {cursos_estudiantes[cursos][h]}")
                                    print(f"Nota 1: {español[cursos][h][0]}")
                                    print(f"Nota 2: {español[cursos][h][1]}")
                                    print(f"Nota 3: {español[cursos][h][2]}")
                                    print(f"Promedio: {prom_espa[cursos][h]}")
                                    print(f"Estado de la asignatura: {gano_perdio_espa[cursos][h]}")
                            elif id_profe in id_profes_reli[cursos] and contador_reli==len(cursos_estudiantes[cursos]) and selec_compe==3:
                                for h in range(len(cursos_estudiantes[cursos])):
                                    print(f"Nombre: {cursos_estudiantes[cursos][h]}")
                                    print(f"Nota 1: {religion[cursos][h][0]}")
                                    print(f"Nota 2: {religion[cursos][h][1]}")
                                    print(f"Nota 3: {religion[cursos][h][2]}")
                                    print(f"Promedio: {prom_reli[cursos][h]}")
                                    print(f"Estado de la asignatura: {gano_perdio_reli[cursos][h]}")
                            elif id_profe in id_profes_art[cursos] and contador_art==len(cursos_estudiantes[cursos]) and selec_compe==4:
                                for h in range(len(cursos_estudiantes[cursos])):
                                    print(f"Nombre: {cursos_estudiantes[cursos][h]}")
                                    print(f"Nota 1: {arte[cursos][h][0]}")
                                    print(f"Nota 2: {arte[cursos][h][1]}")
                                    print(f"Nota 3: {arte[cursos][h][2]}")
                                    print(f"Promedio: {prom_art[cursos][h]}")
                                    print(f"Estado de la asignatura: {gano_perdio_art[cursos][h]}")
                            elif id_profe in id_profes_ing[cursos] and contador_ing==len(cursos_estudiantes[cursos]) and selec_compe==5:
                                for h in range(len(cursos_estudiantes[cursos])):
                                    print(f"Nombre: {cursos_estudiantes[cursos][h]}")
                                    print(f"Nota 1: {ingles[cursos][h][0]}")
                                    print(f"Nota 2: {ingles[cursos][h][1]}")
                                    print(f"Nota 3: {ingles[cursos][h][2]}")
                                    print(f"Promedio: {prom_ing[cursos][h]}")
                                    print(f"Estado de la asignatura: {gano_perdio_ing[cursos][h]}")
                            elif id_profe in id_profes_soc[cursos] and contador_soc==len(cursos_estudiantes[cursos]) and selec_compe==6:
                                for h in range(len(cursos_estudiantes[cursos])):
                                    print(f"Nombre: {cursos_estudiantes[cursos][h]}")
                                    print(f"Nota 1: {sociales[cursos][h][0]}")
                                    print(f"Nota 2: {sociales[cursos][h][1]}")
                                    print(f"Nota 3: {sociales[cursos][h][2]}")
                                    print(f"Promedio: {prom_soc[cursos][h]}")
                                    print(f"Estado de la asignatura: {gano_perdio_soc[cursos][h]}")
                            else:
                                print("No se puede ver el informe, asegurese de haber digitado TODAS las notas o haber seleccionado una competencia para el informe")
                            while True:
                                x=input("Digite (x) para continuar: ")
                                if x=="x" or x=="X":
                                    break
                                else:
                                    print("!!!!!!!!!!")
                        elif opcion_profe==4:
                            abierto=False
                            continuar=False
                else:
                    pasar=False
                    continuar=False
    elif rol==3:
        continuar=True
        while continuar:
            pasar=True
            while pasar:
                no_sabe=0
                no_esta=0
                xxx=0
                gg=0
                print("1)Iniciar sesion")
                print("2)Crear usuario")
                print("3)Salir")
                while True:
                    try:
                        opt=int(input())
                        if opt==1 or opt==2 or opt==3:
                            break
                        else:
                            print("Digite las opciones correctamente")
                    except:
                        print("No valido")
                listo=[]
                if opt==3:
                    pasar=False
                    continuar=False
                    continue
                elif opt==2:
                    print("Digite su cedula")
                    while True:
                        try:
                            id_estudiante=int(input())
                            if id_estudiante>=999999 and id_estudiante<10000000000:
                                break
                            else:
                                print("Rango de numero de identificacion(7-10)")
                        except:
                            print("No valido")
                    B1=0
                    C1=0
                    hh=0
                    for i in range(len(lista_id_estudiante)):
                        B1 += 1
                        if id_estudiante in lista_id_estudiante[i]:
                            idx=lista_id_estudiante[i].index(id_estudiante)
                            if lista_usuario_estudiante[i][idx]!="":
                                print("Este estudiante ya tiene una cuenta con un usuario creado")
                                C1 += 1
                                hh=1
                                break
                            else:
                                indice=lista_id_estudiante[i].index(id_estudiante)
                                cursos=i
                                print(f"Usuario creado para {cursos_estudiantes[cursos][indice]}")
                                print(f"Curso: {i+6}")
                        else:
                            C1 += 1
                    if hh==1:
                        continue
                    elif B1==C1:
                        print("Numero de documento no registrado ")
                        continue
                    else:
                        partes=cursos_estudiantes[cursos][indice]
                        partes=partes.lower()
                        partes=partes.split()
                        usuario=partes[0][0]+partes[1][0]+partes[2]
                        while usuario in todos_usuarios:
                            extra = random.choice(caracteres_especiales)
                            usuario = usuario + extra
                        todos_usuarios.append(usuario)
                        lista_usuario_estudiante[cursos][indice]=usuario
                        contraseñas_generadas = set()

                        longitud = 8
                        contraseña_unica = ""

                        while True:

                            mayus = random.choice(string.ascii_uppercase)
                            minus = random.choice(string.ascii_lowercase)
                            numero = random.choice(string.digits)
                            simbolo = random.choice("!@#$%^&*()-_=+?")
                            todos = string.ascii_letters + string.digits + "!@#$%^&*()-_=+?"
                            restantes = [random.choice(todos) for _ in range(longitud - 4)]
                            lista = [mayus, minus, numero, simbolo] + restantes
                            random.shuffle(lista)
                            contraseña = "".join(lista)
                            
                            if contraseña not in contraseñas_generadas:
                                contraseñas_generadas.add(contraseña)
                                contraseña_unica = contraseña
                                break
                        lista_contraseña_estudiante[cursos][indice]=contraseña_unica
                        print(f"Usuario: {usuario}")
                        print(f"Contraseña: {contraseña_unica}")

                elif opt==1:
                    bloqueado=3
                    gg=0
                    estudiante=input("Digite su usuario: ")
                    while bloqueado!=0:
                        
                        if estudiante=="":
                            bloqueado=0
                            print("No digito usuario")
                            gg=1
                            break
                        else:
                            print("")
                        for i in range(len(lista_usuario_estudiante)):
                            no_sabe += 1
                            if estudiante in lista_usuario_estudiante[i] and estudiante not in lista_estudiantes_bloqueados:
                                indice=lista_usuario_estudiante[i].index(estudiante)
                                id_estudiante=lista_id_estudiante[i][indice]
                                contraseña_estudiante=input("Digite su contraseña: ")
                        
                        
                                if lista_contraseña_estudiante[i][indice]==contraseña_estudiante:
                                    cursos=i
                                    hola=cursos_estudiantes[cursos][indice]
                                    bloqueado=0
                                    pasar=False
                                    break
                                else:
                                    print("Contraseña incorrecta")
                                    bloqueado=bloqueado-1
                                    print(f"Le quedan {bloqueado} intentos")
                                    if bloqueado==0:
                                        lista_estudiantes_bloqueados.append(estudiante)
                                        print(f"El usuario {estudiante} fue bloqueado por exceder el limite de intentos")
                                        xxx=1
                                    break
                            elif estudiante in lista_estudiantes_bloqueados:
                                print("Este usuario esta bloqueado, consulte con el coordinador para que lo desbloquee")
                                bloqueado=0
                                xxx=1
                                break
                            else:
                                no_esta += 1
                        if no_sabe==no_esta:
                            print("Usuario no encontrado")
                            xxx=1
                            break
                    if xxx==1:
                        break
                    if gg==1:
                        break
                    abierto=True
                    while abierto:
                        print("///////BIENVENIDO A LA ESCUELA ADSO.COM///////")
                        print("///////Menu de Estudiante///////")
                        print("-----INFORMACION DEL ESTUDIANTE-----")
                        print(f"Nombre: {hola}")
                        print(f"Numero de documento: {id_estudiante}")
                        print(f"Grado: {cursos+6}")
                        print("-----PROFESORES-----")
                        listo=[]
                        if profes_mate[cursos]:
                            print(f"Profesor de Matematicas: {profes_mate[cursos][0]}")
                        else:
                            print("Aun no tiene profesor en matematicas")
                        if profes_espa[cursos]:
                            print(f"Profesor de Español: {profes_espa[cursos][0]}")
                        else:
                            print("Aun no tiene profesor en Español")
                        if profes_reli[cursos]:
                            print(f"profesor de Religion: {profes_reli[cursos][0]}")
                        else:
                            print("Aun no tiene profesor en Religion")
                        if profes_art[cursos]:
                            print(f"profesor de Arte: {profes_art[cursos][0]}")
                        else:
                            print("Aun no tiene profesor en Arte")
                        if profes_ing[cursos]:
                            print(f"profesor de Ingles: {profes_ing[cursos][0]}")
                        else:
                            print("Aun no tiene profesor en Ingles")
                        if profes_soc[cursos]:
                            print(f"profesor de Sociales: {profes_soc[cursos][0]}")
                        else:
                            print("Aun no tiene profesor en Sociales")
                        print("<><><><><><><><><><><><><><><><><><><><><><><>")
                        print("Que actividad desea realizar")
                        print("1)Ver asignaturas ganadas y perdidas")
                        print("2)Ver asignaturas habilitadas")
                        print("3)Ver promedio y puesto en el curso")
                        print("4)Ver notificaciones")
                        print("5)Cerrar sesion")
                        while True:
                            try:
                                opt=int(input())
                                if opt>=1 and opt<=5:
                                    break
                                else:
                                    print("Digite las opciones correctamente")
                            except:
                                print("No valido")
                        if opt==1:
                            salida="f"
                            while salida!="X":
                                if matematicas[cursos][indice]!=0:
                                    print("--------Matematicas----------")
                                    print(f"Nota 1) {matematicas[cursos][indice][0]}")
                                    print(f"Nota 2) {matematicas[cursos][indice][1]}")
                                    print(f"Nota 3) {matematicas[cursos][indice][2]}")
                                    print(f"Promedio) {prom_mate[cursos][indice]}")
                                    print(f"Estado de la competencia) {gano_perdio_mate[cursos][indice]}")
                                else:
                                    print("Aun no tiene notas registradas en matematicas")
                                if español[cursos][indice]!=0:
                                    print("--------Español----------")
                                    print(f"Nota 1) {español[cursos][indice][0]}")
                                    print(f"Nota 2) {español[cursos][indice][1]}")
                                    print(f"Nota 3) {español[cursos][indice][2]}")
                                    print(f"Promedio) {prom_espa[cursos][indice]}")
                                    print(f"Estado de la competencia) {gano_perdio_espa[cursos][indice]}")
                                else:
                                    print("Aun no tiene notas registradas en español")
                                if religion[cursos][indice]!=0:
                                    print("--------Religion----------")
                                    print(f"Nota 1) {religion[cursos][indice][0]}")
                                    print(f"Nota 2) {religion[cursos][indice][1]}")
                                    print(f"Nota 3) {religion[cursos][indice][2]}")
                                    print(f"Promedio) {prom_reli[cursos][indice]}")
                                    print(f"Estado de la competencia) {gano_perdio_reli[cursos][indice]}")
                                else:
                                    print("Aun no tiene notas registradas en religion")
                                if arte[cursos][indice]!=0:
                                    print("--------Arte----------")
                                    print(f"Nota 1) {arte[cursos][indice][0]}")
                                    print(f"Nota 2) {arte[cursos][indice][1]}")
                                    print(f"Nota 3) {arte[cursos][indice][2]}")
                                    print(f"Promedio) {prom_art[cursos][indice]}")
                                    print(f"Estado de la competencia) {gano_perdio_art[cursos][indice]}")
                                else:
                                    print("Aun no tiene notas registradas en arte")
                                if ingles[cursos][indice]!=0:
                                    print("--------Ingles----------")
                                    print(f"Nota 1) {ingles[cursos][indice][0]}")
                                    print(f"Nota 2) {ingles[cursos][indice][1]}")
                                    print(f"Nota 3) {ingles[cursos][indice][2]}")
                                    print(f"Promedio) {prom_ing[cursos][indice]}")
                                    print(f"Estado de la competencia) {gano_perdio_ing[cursos][indice]}")
                                else:
                                    print("Aun no tiene notas registradas en ingles")
                                if sociales[cursos][indice]!=0:
                                    print("--------Sociales----------")
                                    print(f"Nota 1) {sociales[cursos][indice][0]}")
                                    print(f"Nota 2) {sociales[cursos][indice][1]}")
                                    print(f"Nota 3) {sociales[cursos][indice][2]}")
                                    print(f"Promedio) {prom_soc[cursos][indice]}")
                                    print(f"Estado de la competencia) {gano_perdio_soc[cursos][indice]}")
                                else:
                                    print("Aun no tiene notas registradas en sociales")
                                while True:
                                    salida=input("Digite (x) para salir")
                                    salida=salida.upper()
                                    if salida=="X":
                                        break
                                    else:
                                        print("!!!!!!!!")
                        elif opt==2:
                            M=0
                            E=0
                            R=0
                            A=0
                            I=0
                            S=0
                            habilitar=[]
                            if matematicas[cursos][indice]!=0:
                                M=1
                            if español[cursos][indice]!=0:
                                E=1
                            if religion[cursos][indice]!=0:
                                R=1
                            if arte[cursos][indice]!=0:
                                A=1
                            if ingles[cursos][indice]!=0:
                                I=1
                            if sociales[cursos][indice]!=0:
                                S=1
                            if M==1:
                                if prom_mate[cursos][indice]<7:
                                    habilitar.append("Matematicas")
                                    print("Perdio matematicas")
                            else:
                                print("Aun no tienes notas en matematicas")
                            if E==1:
                                if prom_espa[cursos][indice]<7:
                                    print("Perdio español")
                                    habilitar.append("Español")
                            else:
                                print("Aun no tienes notas en español")
                            if R==1:
                                if prom_reli[cursos][indice]<7:
                                    print("Perdio religion")
                                    habilitar.append("Religion")
                            else:
                                print("Aun no tienes notas en religion")
                            if A==1:
                                if prom_art[cursos][indice]<7:
                                    print("Perdio arte")
                                    habilitar.append("Arte")
                            else:
                                print("Aun no tienes notas en arte")
                            if I==1:
                                if prom_ing[cursos][indice]<7:
                                    print("Perdio ingles")
                                    habilitar.append("Ingles")
                            else:
                                print("Aun no tienes notas en ingles")
                            if S==1:
                                if prom_soc[cursos][indice]<7:
                                    print("Perdio sociales")
                                    habilitar.append("Sociales")
                            else:
                                print("Aun no tienes notas en sociales")
                            if len(habilitar)>3:
                                print("No puede habilitar, tiene mas de 3 competencias perdidas")
                            elif M==1 and E==1 and R==1 and A==1 and I==1 and S==1:
                                if len(habilitar)!=0:
                                    print(f"Competencias que debe habilitar: {habilitar}")
                                else:
                                    print("No debe habilitar")
                            else:
                                print("Aun no se le han registrado las notas de todas las competencias")
                            while True:
                                x=input("Digite (x) para continuar: ")
                                if x=="x" or x=="X":
                                    break
                                else:
                                    print("!!!!!!!!!!")
                                        
                        elif opt==3:
                            promedio_general=0
                            contador_mate = sum(1 for x in matematicas[cursos] if isinstance(x, list))
                            contador_espa = sum(1 for x in español[cursos] if isinstance(x, list))
                            contador_reli = sum(1 for x in religion[cursos] if isinstance(x, list))
                            contador_art  = sum(1 for x in arte[cursos] if isinstance(x, list))
                            contador_ing  = sum(1 for x in ingles[cursos] if isinstance(x, list))
                            contador_soc  = sum(1 for x in sociales[cursos] if isinstance(x, list))

                            if contador_mate!=0 and contador_espa!=0 and contador_reli!=0 and contador_art!=0 and contador_ing!=0 and contador_soc!=0:
                                promedios=[[],[],[],[],[],[]]
                                for f in range(len(prom_mate[cursos])):
                                    promedio_general=(prom_mate[cursos][f]+prom_espa[cursos][f]+prom_reli[cursos][f]+prom_art[cursos][f]+prom_ing[cursos][f]+prom_soc[cursos][f])/6
                                    promedios[cursos].append(promedio_general)
                                datos = list(zip(promedios[cursos],lista_id_estudiante[cursos]))
                                datos.sort(reverse=True)
                                tem_prom[cursos],tem_id[cursos]= map(list, zip(*datos))

                                puesto=tem_id[cursos].index(id_estudiante)
                                print(f"Tuvo un promedio de {tem_prom[cursos][puesto]} quedo en el puesto {puesto+1}")
                            else:
                                print("Aun no se han digitado sus notas en algunas asignaturas")
                            while True:
                                x=input("Digite (x) para continuar: ")
                                if x=="x" or x=="X":
                                    break
                                else:
                                    print("!!!!!!!!!!")
                        elif opt==4:
                            indice=lista_id_estudiante[cursos].index(id_estudiante)
                            if coment_mate[cursos][indice]!=0:
                                print(f"Mensaje en matematicas: {coment_mate[cursos][indice]}")
                            else:
                                print("Nadie te ha dejado un comentario en matematicas")
                            if coment_espa[cursos][indice]!=0:
                                print(f"Mensaje en español: {coment_espa[cursos][indice]}")
                            else:
                                print("Nadie te ha dejado un comentario en español")
                            if coment_reli[cursos][indice]!=0:
                                print(f"Mensaje en religion: {coment_reli[cursos][indice]}")
                            else:
                                print("Nadie te ha dejado un comentario en religion")
                            if coment_art[cursos][indice]!=0:
                                print(f"Mensaje en arte: {coment_art[cursos][indice]}")
                            else:
                                print("Nadie te ha dejado un comentario en arte")
                            if coment_ing[cursos][indice]!=0:
                                print(f"Mensaje en ingles: {coment_ing[cursos][indice]}")
                            else:
                                print("Nadie te ha dejado un comentario en ingles")
                            if coment_soc[cursos][indice]!=0:
                                print(f"Mensaje en sociales: {coment_soc[cursos][indice]}")
                            else:
                                print("Nadie te ha dejado un comentario en sociales")
                            while True:
                                x=input("Digite (x) para continuar: ")
                                if x=="x" or x=="X":
                                    break
                                else:
                                    print("!!!!!!!!!!")
                        elif opt==5:
                            break
    elif rol==4:
        break
