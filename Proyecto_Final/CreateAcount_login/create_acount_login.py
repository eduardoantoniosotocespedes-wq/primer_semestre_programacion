def medical_visit_registration_systemdef():#creando funcion entera
    print("""
////SISTEMA DE CONTROL DE VISITAS MEDICAS///""")
    create_acount()#llamando a la funcion crear cuenta
employee  =[]
password =[]
def create_acount():#creando funcion crear cuenta y ingresar
    while True:
        print("--Eliga una una de las opciones.--")
        print("*1.-Crear cuenta.")
        print("*2.-Ingresar.")
        print("///para salir escriba (SALIR).")
        print(" ")
        initial =(input("responda aqui: ")).upper().strip()#error si se poone un especio vacio  letras
        if initial.isdigit(): #usando este metodo para separar valorres str i int
            option = int(initial)
            if option == 1:#condicional para crear cuenta
                user = str(input("///Crea tu nombre de usuario: ")).lower().strip().split()
                clave = str(input("///Crea tu contraseña contraseña: ")).lower().strip().split()
                if user not in employee:
                    employee.append(user)#metodos para agregar variables a las listas
                    password.append(clave)
                    print("///Cuenta creada con exito.")
                    print("")
                else:
                    print("///Este usuario ya existe ingrese otro.") 
                    print("")   
            elif option == 2: #condicional para ingresar 
                user =str(input("///Ingrese su nombre de usuario: ")).lower().strip().split()
                clave =str(input("///Ingrese su contraseña: ")).lower().strip().split()
                if user in employee:
                    user_1 = employee.index(user)#metodo para buscar su pocicion en la lista 
                    if password[user_1] == clave:#comparacion de pociciones en laslistas
                        print(f"///Bienvenido al sistema ")
                        main_menu()
                        break #aqui pondre el menu iteractivo despues de pasar el login o creaccion de cuenata
                    else:
                        print("///Usuario o contraseña incorrecta.") 
                else:
                    print("///Este usuario no existe.")           
            else:
                print("///Opcion no valida, intente denuevo.")       
        else:
            option = str(initial)#opcion de cerrar el progrrma con la palabra pedida en la diapositiva
            if option == "SALIR":
                print("///saliendo...")
                break
            else:
                print("///Opcion desconocida, intente denuevo")     
names = []
last_names = []
ages = []
personal_information = []
diagnosis = []

def main_menu():
    while True:
        print("""
///MENU PRINCIPAL///
1.-AGREGAR PACIENTE.
2.-VER INFORMACION DEL PACIENTE.
3.-EDITAR INFORMACION DEL PACIENTE.
4.-ELIMINAR PACIENTE.
5.-VOLVER ATRAS.
///Para salir escriba (SALIR)
              """)
        initial = input("///Responda aqui: ").strip().upper()
        if initial.isdigit():
            option = int(initial)
            if option == 1:
                print("///Agregar paciente.")
                add()     
            elif option == 2:
                print("///Ver informacion del paciente.")
                see_information()
            elif option == 3:
                print("///Editar informacion del paciente.")
                edit_information()
            elif option == 4:
                print("///Eliminar al paciente.")
                delete_patient()
            elif option == 5:
                print("///Volver atras.")
                print("")
                go_back()
                break
            else:
                print("///Opcion invalida, intente denuevo.")       
        else:
            option = str(initial)
            if option == "SALIR":
                print("///Saliendo...")
                break
            else:
                print("///Opcion invalida, intente denuevo.")

def add():
    print("///INGRESE LOS DATOS DE SU PACIENTE.")
    full_name = str(input("///Nombre completo: ")).strip().lower()
    last_name  = str(input("///Apellidos: ")).strip().lower()
    age = str(input("///Edad: ")).strip().lower()
    information = str(input("///Ingrese el informe medico de su paciente: ")).strip().lower()
    diag = str(input("///Escriba el diagnostico de su paciente: ").strip())
    if full_name not in names:
        names.append(full_name)
        last_names.append(last_name)
        ages.append(age)
        personal_information.append(information)
        diagnosis.append(diag)
        print("///Informacion guardada con exito.")
    else:
        print("///Error, el paciente existe, intente denuevo.")

def see_information():
    person = str(input("/// Ingrese el nombre completo de el paciente que desee ver: ")).strip().lower()
    person_2 = str(input("///Ingrese los apellidos del paciente: ")).strip().lower()
    if person in names:
        one = names.index(person)
        if last_names[one]== person_2:
            print(" ")
            print(f"""///INFORMACION DEL PACIENTE
1.- NOMBRES: {names[one].capitalize()}.
2.- APELLIDOS: {last_names[one].capitalize()}.
3.- EDAD:{ages[one].capitalize()} años.
4.- INFORME MEDICO: {personal_information[one].capitalize()}.
5.- DIAGNOSTICO: {diagnosis[one].capitalize()}.
                                    """)
        else:
            print("///El paciente no fue encontrado o no existe, intente denuevo.")    
    else:
        print("///El paciente no fue encontrado o no existe, intente denuevo.")    

def edit_information():
    print(" ")
    print("""///Elija que es lo que quieres editar///
1.-NOMBRES.
2.-APELLIDS.
3.-EDAD.
4.-INFORME MEDICO.
5.-DIAGNOSTICO.
                        """)
    initial = input("///responda aqui: ")
    if initial.isdigit():
        option = int(initial)
        if option == 1:
            print("///Cambiando nombres.")
            remplazar(names) 
        elif option == 2:
            print("///Cambiando apellidos.")
            remplazar(last_names)
        elif option == 3:
            print("///Cambiando edad.")
            remplazar(ages)
        elif option == 4:
            print("///Cambiando informe medico.")
            remplazar(personal_information)
        elif option == 5:
            print("///Cambiando diacnostico.")
            remplazar(diagnosis)
    
def remplazar(lista):
    name = str(input("///Ingrese el nombre de la persona a cambiar informacion: "))
    if name in names:
        info_replace = names.index(name)
        new_info = str(input("///Ingrese la nueva informacion: ").strip().lower())
        old_info = lista[info_replace]
        lista[info_replace] = lista[info_replace].replace(old_info, new_info)
        print("///informacion cambiada con exito.")
        print(f"{old_info} fue remplazada por: {new_info}") 
    else:
                print("///informacion a remplazar no encontrada, intente denuevo.")

def delete_patient():
    print("///INGRESE EL NOMBRE Y APELLIDO DEL PACIENTE A ELIMINAR.")
    full_name = str(input("///Nombre completo: ")).strip().lower()
    last_name  = str(input("///Apellidos: ")).strip().lower()
    if full_name in names and last_name in last_names:
        place = names.index(full_name)
        names.pop(place)
        last_names.pop(place)
        ages.pop(place)
        personal_information.pop(place)
        diagnosis.pop(place)
        print(f"///El paciente {full_name} fue eliminado con exito.")
        print("///pacientes: ",names,  "#esta lista no deberia verse, la muestro para que e entineda mejor")#este no deberia verse ya que es una lista, le muestro para que vea qu esta en la lista
    else:
        print("///Error, el paciente no existe.")
def go_back():
    create_acount()

medical_visit_registration_systemdef()