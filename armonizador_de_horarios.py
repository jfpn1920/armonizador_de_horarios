import random
ids = []
actividades = []
dias = []
horas_inicio = []
horas_fin = []
lugares = []
responsables = []
estados = []
observaciones = []
#--------------------------------------------#
#--|menu_principal_armonizador_de_horarios|--#
#--------------------------------------------#
while True:
    print("menu principal armonizador de horarios")
    print("1) registrar horario")
    print("2) editar horario")
    print("3) eliminar horario")
    print("4) buscar horario")
    print("5) lista de datos")
    print("6) salir")
    opcion = input("seleccione una opción: ")
    #-----------------------#
    #--|registrar_horario|--#
    #-----------------------#
    if opcion == "1":
        if len(ids) == 0:
            id_horario = 1
        else:
            id_horario = ids[-1] + 1
        actividad = input("nombre de la actividad: ")
        dia = input("día de la semana: ")
        hora_inicio = input("hora de inicio: ")
        hora_fin = input("hora de finalización: ")
        lugar = input("lugar: ")
        responsable = input("responsable: ")
        estado = input("estado (programado, en curso o finalizado): ")
        observacion = input("observación: ")
        ids.append(id_horario)
        actividades.append(actividad)
        dias.append(dia)
        horas_inicio.append(hora_inicio)
        horas_fin.append(hora_fin)
        lugares.append(lugar)
        responsables.append(responsable)
        estados.append(estado)
        observaciones.append(observacion)
        print("horario registrado correctamente.")
        print("id:", id_horario)
    #--------------------#
    #--|editar_horario|--#
    #--------------------#
    elif opcion == "2":
        if len(ids) == 0:
            print("no existen horarios registrados.")
        else:
            print("editar horario")
            for i in range(len(ids)):
                print(f"{ids[i]} | {actividades[i]} | {dias[i]} | {horas_inicio[i]} - {horas_fin[i]}")
            id_buscar = int(input("ingrese la id del horario: "))
            if id_buscar in ids:
                posicion = ids.index(id_buscar)
                print("datos actuales")
                print(f"{ids[posicion]} | {actividades[posicion]} | {dias[posicion]}")
                actividades[posicion] = input("nueva actividad: ")
                dias[posicion] = input("nuevo día: ")
                horas_inicio[posicion] = input("nueva hora de inicio: ")
                horas_fin[posicion] = input("nueva hora de finalización: ")
                lugares[posicion] = input("nuevo lugar: ")
                responsables[posicion] = input("nuevo responsable: ")
                estados[posicion] = input("nuevo estado: ")
                observaciones[posicion] = input("nueva observación: ")
                print("horario actualizado correctamente.")
            else:
                print("id no encontrada.")
    #----------------------#
    #--|eliminar_horario|--#
    #----------------------#
    elif opcion == "3":
        if len(ids) == 0:
            print("no existen horarios registrados.")
        else:
            print("eliminar horario")
            for i in range(len(ids)):
                print(f"{ids[i]} | {actividades[i]} | {dias[i]}")
            id_buscar = int(input("ingrese la id del horario: "))
            if id_buscar in ids:
                posicion = ids.index(id_buscar)
                print("datos del horario")
                print(f"{ids[posicion]} | {actividades[posicion]} | {dias[posicion]}")
                respuesta = input("¿desea eliminar este horario? (s/n): ")
                if respuesta.upper() == "S":
                    ids.pop(posicion)
                    actividades.pop(posicion)
                    dias.pop(posicion)
                    horas_inicio.pop(posicion)
                    horas_fin.pop(posicion)
                    lugares.pop(posicion)
                    responsables.pop(posicion)
                    estados.pop(posicion)
                    observaciones.pop(posicion)
                    print("horario eliminado correctamente.")
                else:
                    print("el horario no fue eliminado.")
            else:
                print("id no encontrada.")
    #--------------------#
    #--|buscar_horario|--#
    #--------------------#
    elif opcion == "4":
        if len(ids) == 0:
            print("no existen horarios registrados.")
        else:
            print("buscar horario")
            id_buscar = int(input("ingrese la id del horario: "))
            if id_buscar in ids:
                posicion = ids.index(id_buscar)
                print("id:", ids[posicion])
                print("actividad:", actividades[posicion])
                print("día:", dias[posicion])
                print("hora de inicio:", horas_inicio[posicion])
                print("hora de finalización:", horas_fin[posicion])
                print("lugar:", lugares[posicion])
                print("responsable:", responsables[posicion])
                print("estado:", estados[posicion])
                print("observación:", observaciones[posicion])
            else:
                print("id no encontrada.")
    #--------------------#
    #--|lista_de_datos|--#
    #--------------------#
    elif opcion == "5":
        if len(ids) == 0:
            print("no existen horarios registrados.")
        else:
            programados = 0
            en_curso = 0
            finalizados = 0
            lunes = 0
            martes = 0
            miercoles = 0
            jueves = 0
            viernes = 0
            sabado = 0
            domingo = 0
            print("lista de datos")
            for i in range(len(ids)):
                print(f"{ids[i]} | {actividades[i]} | {dias[i]} | {horas_inicio[i]} - {horas_fin[i]} | {estados[i]}")
                if estados[i].lower() == "programado":
                    programados += 1
                elif estados[i].lower() == "en curso":
                    en_curso += 1
                elif estados[i].lower() == "finalizado":
                    finalizados += 1
                if dias[i].lower() == "lunes":
                    lunes += 1
                elif dias[i].lower() == "martes":
                    martes += 1
                elif dias[i].lower() == "miercoles":
                    miercoles += 1
                elif dias[i].lower() == "miércoles":
                    miercoles += 1
                elif dias[i].lower() == "jueves":
                    jueves += 1
                elif dias[i].lower() == "viernes":
                    viernes += 1
                elif dias[i].lower() == "sabado":
                    sabado += 1
                elif dias[i].lower() == "sábado":
                    sabado += 1
                elif dias[i].lower() == "domingo":
                    domingo += 1
            print("estadísticas armonizador de horarios")
            print("cantidad de horarios:", len(ids))
            print("programados:", programados)
            print("en curso:", en_curso)
            print("finalizados:", finalizados)
            print("lunes:", lunes)
            print("martes:", martes)
            print("miércoles:", miercoles)
            print("jueves:", jueves)
            print("viernes:", viernes)
            print("sábado:", sabado)
            print("domingo:", domingo)
            posicion = random.randint(0, len(ids) - 1)
            print("horario seleccionado")
            print("id:", ids[posicion])
            print("actividad:", actividades[posicion])
            print("día:", dias[posicion])
            print("hora de inicio:", horas_inicio[posicion])
            print("hora de finalización:", horas_fin[posicion])
            print("lugar:", lugares[posicion])
            print("responsable:", responsables[posicion])
            print("estado:", estados[posicion])
            print("observación:", observaciones[posicion])
    #------------------------------#
    #--|salir_del_menu_principal|--#
    #------------------------------#
    elif opcion == "6":
        print("gracias por utilizar el armonizador de horarios.")
        break
    else:
        print("opción no válida.")