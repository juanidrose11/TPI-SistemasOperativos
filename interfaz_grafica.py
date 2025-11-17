import customtkinter as ctk #libreria para interfaz grafica custom
from tkinter import filedialog #libreria para abrir archivos
import lector_csv as lector #importa el modulo lector_csv.py
import procesos as pro #importa el modulo procesos.py
import simulador as s #importa el modulo simulador.py

#variables globales
texto_tiempo = None #para el tiempo en las estadisticas, es un label
logs = None #para los logs en las estadisticas, es un textbox
viejos_logs = [] # para guardar logs que ya se imprimieron

#funcion para la interfaz
def iniciar_interfaz(Particiones):
    #configuracion de la ventana principal
    ctk.set_appearance_mode("system")  # modo de color (system, dark, ligth)
    ctk.set_default_color_theme("lavender.json")  # tema de color (es el archivo json)
    ventana = ctk.CTk() #color de fondo de la ventana
    ventana.title("Simulador del Equipo KernelCrew") #titulo de la ventana
    ventana.geometry("1024x680") #tamaño de la ventana cuando no esta en zoom
    ventana.after(1, lambda: ventana.state('zoomed')) #espera y luego pone en pantalla grande

    def mostrar_procesos(listaProcesos):
    #limpiar los widgets de datos anteriores menos  el título
        if listaProcesos:
            for widget in subventana_procesos.winfo_children():
                # esta condición ya asegura que el widget del título no se destruya
                if widget != titulo_procesos: 
                    widget.destroy()
                               
            # config de las columnas para la tabla de procesos
            subventana_procesos.grid_columnconfigure((0, 1, 2, 3, 4), weight=1) # 5 columnas
            #titulos de los datos 
            encabezados = ["ID", "Tamaño", "Arribo", "Irrupcion", "Estado"]
            
            # aca agrego el encabezado
            for col, texto_encabezados in enumerate(encabezados):
                encabezados_label = ctk.CTkLabel(
                    subventana_procesos,
                    text=texto_encabezados,
                    font=("Segoe UI Variable Display Semib", 18, "bold"),
                    anchor="center"
                )
                # fila 0 para los encabezados
                encabezados_label.grid(row=0, column=col, padx=5, pady=(45, 5), sticky="nsew") 

            #mostrar cada proceso en su propia fila (a partir de la fila 1)
            for i, proceso in enumerate(listaProcesos):
                row_index = i + 1   
                datos_proceso = [
                    proceso.idproceso,
                    f"{proceso.tamaño}K",
                    proceso.tiempoArribo,
                    proceso.tiempoIrrupcion,
                    proceso.estado
                ]              
                # se crea una etiqueta para cada dato en su columna respectivamente
                for col, dato in enumerate(datos_proceso):
                    datos_label = ctk.CTkLabel(
                        subventana_procesos,
                        text=str(dato),
                        font=("Segoe UI Variable Display Semib", 18),
                        anchor="center" 
                    )
                    datos_label.grid(row=row_index, column=col, padx=5, pady=1, sticky="nsew")
        elif not listaProcesos: #si no hay procesos
            # mensaje inicial
            mensaje_inicial_procesos = ctk.CTkLabel(
                subventana_procesos, 
                text="No hay ningun proceso\nPuede cargarlos en el boton:\n'Abrir archivo CSV'",
                font=("Segoe UI Variable Display Semib", 18), 
                anchor="center",
                width=320
            )
            # centrar el mensaje
            mensaje_inicial_procesos.place(x=20, y=100)      
                
    #cargar particiones en su subventana
    def mostrar_particiones(particiones):
        # elimina particiones anteriores
        for widget in subventana_particiones.winfo_children():
            if widget != titulo_particiones:
                widget.destroy()
        # config de las columnas para la tabla de particiones
        subventana_particiones.grid_columnconfigure((0, 1, 2, 3), weight=3) #4 columnas
        #titulos de los datos 
        encabezados = ["ID", "Direccion de comienzo","Tamaño", "Proceso cargado", "Fragmentacion interna","Estado"]
        # aca agrego el encabezado
        for col, texto_encabezados in enumerate(encabezados):
            encabezados_label = ctk.CTkLabel(
                subventana_particiones,
                text=texto_encabezados,
                font=("Segoe UI Variable Display Semib", 16, "bold"),
                anchor="center"
            )
            # fila 0 para los encabezados
            encabezados_label.grid(row=0, column=col, padx=5, pady=(40, 5), sticky="nsew")
        #mostrar cada proceso en su propia fila (a partir de la fila 1)
        for i, particion in enumerate(particiones):
            row_index = i + 1
            datos_particion = [
                particion.par_id,
                particion.dir_comienzo,
                f"{particion.tamaño}K",
                particion.id_proceso,
                f"{particion.frag_int}k",
                particion.estado
            ]
            # se crea una etiqueta para cada dato en su columna respectivamente
            for col, dato in enumerate(datos_particion):
                datos_label = ctk.CTkLabel(
                    subventana_particiones,
                    text=str(dato),
                    font=("Segoe UI Variable Display Semib", 16),
                    anchor="center" 
                )
                datos_label.grid(row=row_index, column=col, padx=5, pady=1, sticky="nsew")
            
    #cargar proceso en la subventana de cpu
    def mostrar_cpu(proceso_cpu):
        for widget in subventana_cpu.winfo_children():
            if widget != titulo_cpu:
                widget.destroy()
        if proceso_cpu:
            texto = (f"Ejecutando: {proceso_cpu.idproceso}\n"
                    f"Tamaño: {proceso_cpu.tamaño}K\n"
                    f"Arribo: {proceso_cpu.tiempoArribo}\n"
                    f"Irrupcion: {proceso_cpu.tiempoIrrupcion}\n"
                    f"Estado: {proceso_cpu.estado}\n"
                    f"Tiempo restante: {proceso_cpu.tiempo_res}\n"
                    f"Particion asignada: {proceso_cpu.idPart}")
            fila = ctk.CTkLabel(
                subventana_cpu,
                text=texto,
                font=("Segoe UI Variable Display Semib", 18), 
                anchor="w",
                width=320,
                justify="left"
            )
            fila.place(x=10, y=50)
        elif not proceso_cpu:
            fila = ctk.CTkLabel(
                subventana_cpu, 
                text="CPU Libre\nNo hay ningun proceso ejecutandose",
                font=("Segoe UI Variable Display Semib", 16), 
                anchor="w",
                width=320
            )
            fila.place(x=10, y=50)
    
    #estadisticas
    def mostrar_estadisticas(tiempo,nuevos_logs,listos,suspendidos):
        global texto_tiempo, logs, viejos_logs
        
        # actualizar el label del tiempo
        texto_tiempo.configure(text=f'⌛ Tiempo total: {tiempo} segundos\nProcesos listos: {listos} | Procesos suspendidos: {suspendidos}')
        
        #insertar el nuevo log en el textbox
        for nuevo_log in nuevos_logs:
            if nuevo_log not in viejos_logs:
                logs.insert(index="end", text=f"{tiempo}- {nuevo_log}\n")
                logs.see("end") # scrolear al final
                viejos_logs.append(nuevo_log)
    
    def estadisticas_finales(lista):
        subventana_estadisticas_finales = ctk.CTkTextbox(
            subventana_estadisticas,
            width=600,
            height=180,
            font=("Segoe UI Variable Display Semib", 20)
            )
        subventana_estadisticas_finales.place(x=15,y=400)
        subventana_estadisticas_finales.insert(index="end",text=f"Estadisticas finales\n")
        for dato in lista:
            subventana_estadisticas_finales.insert(index="end",text=f"\n{dato}")
        
        

    #boton para iniciar la simulacion
    def boton_simular():
        global texto_tiempo, logs
        if pro.listaProcesos:
            #desactivar botones
            boton_abrir.configure(state="disabled")
            boton_simular.configure(state="disabled")
        # antes de iniciar se asegura de que haya procesos cargados
        if not pro.listaProcesos:
            print("Error: No hay procesos cargados para simular.")
            return
        
        #label que muestra el tiempo                
        texto = (f'⌛ Tiempo total: {0} segundos\nProcesos listos: {0} | Procesos suspendidos: {0}')
        texto_tiempo = ctk.CTkLabel(
            subventana_estadisticas,
            width=600,
            height=20,
            font=("Segoe UI Variable Display Semib", 20),
            text=texto,
            )
        texto_tiempo.place(x=15,y=50)
        #subventana de logs
        logs = ctk.CTkTextbox(
            subventana_estadisticas,
            width=600,
            height=255,
            font=("Segoe UI Variable Display Semib", 20)
            )
        logs.place(x=15, y=120)
        
        # llama a la funcion de inicio de la simulacion
        s.simulador(
            ventana, 
            mostrar_cpu, 
            mostrar_particiones, 
            mostrar_procesos,
            mostrar_estadisticas,
            estadisticas_finales
        )
    
    boton_simular = ctk.CTkButton(ventana, text="🚀 Iniciar Simulacion", command=boton_simular,font=("Segoe UI Variable Display Semib", 18),width=200,height=50)
    boton_simular.place(x=400, y=20)

    #boton para abrir archivo
    def boton_abrir():
        rutaArchivo = filedialog.askopenfilename(title="abrir archivo", filetypes=[("Archivos CSV", "*.csv")]) #title es para el titulo de la ventana, filetypes es para filtrar los tipos de archivos
        if rutaArchivo:
            filasProcesos = lector.lector_csv(rutaArchivo) #lista de procesos leidos del archivo csv
            pro.cargar_procesos(filasProcesos) #llama a la funcion de procesos para cargarlos
            mostrar_procesos(pro.listaProcesos)
            
    boton_abrir = ctk.CTkButton(ventana, text="📁  Abrir archivo CSV", command=boton_abrir,font=("Segoe UI Variable Display Semib", 18),width=200,height=50) #se pone la funcion sin parentesis para que no se ejecute al iniciar la ventana
    boton_abrir.place(x=20, y=20)
    
    '''#boton para pausar la simulacion
    def boton_pausar():
        s.pausar()
    boton_pausar = ctk.CTkButton(ventana, text="⏸️ Pausar Simulacion",command=boton_pausar,font=("Segoe UI Variable Display Semib", 18),width=190,height=50)
    boton_pausar.place(x=720, y=20)
    
    #boton para reanudar la simulacion
    def boton_reanudar():
        s.reanudar()
    boton_pausar = ctk.CTkButton(ventana, text="▶️ Reanudar Simulacion",command=boton_reanudar,font=("Segoe UI Variable Display Semib", 18),width=190,height=50)
    boton_pausar.place(x=928, y=20)'''
    
    #boton para reiniciar todo
    def boton_reiniciar():
        #habilitar los botones
        boton_abrir.configure(state="enabled")
        boton_simular.configure(state="enabled")
        #limpiar subventanas
        for widget in subventana_estadisticas.winfo_children():
            if widget != titulo_estadisticas:
                widget.destroy()
        for widget in subventana_procesos.winfo_children():
            if widget != titulo_procesos:
                widget.destroy()
        # mensaje inicial
        mensaje_inicial_procesos = ctk.CTkLabel(
            subventana_procesos, 
            text="No hay ningun proceso\nPuede cargarlos en el boton:\n'Abrir archivo CSV'",
            font=("Segoe UI Variable Display Semib", 18), 
            anchor="center",
            width=320
        )
        # centrar el mensaje
        mensaje_inicial_procesos.place(x=20, y=100)
        #reinicio la lista de logs
        global viejos_logs
        viejos_logs.clear()
        #reinicio global
        s.reiniciar(ventana)
        
    boton_reiniciar = ctk.CTkButton(ventana, text="🔄 Reiniciar Todo",command=boton_reiniciar,font=("Segoe UI Variable Display Semib", 18),width=190,height=50)
    boton_reiniciar.place(x=720, y=20)

    
    #ventana de estadisticas
    subventana_estadisticas = ctk.CTkFrame(ventana, width=630, height=600,corner_radius=10)
    subventana_estadisticas.place(x=720,y=80)
    subventana_estadisticas.grid_propagate(False)
    titulo_estadisticas = ctk.CTkLabel(subventana_estadisticas,text="📈 Estadisticas", font=("Segoe UI Variable Display Semib", 20))
    titulo_estadisticas.place(x=10,y=10)
    
    # subventana para mostrar los procesos
    subventana_procesos = ctk.CTkFrame(ventana, width=360, height=380, corner_radius=10) 
    subventana_procesos.place(x=20, y=80)
    # esto fuerza a mantener su width=360 y height=380
    subventana_procesos.grid_propagate(False) 
    # mensaje inicial
    mensaje_inicial_procesos = ctk.CTkLabel(
        subventana_procesos, 
        text="No hay ningun proceso\nPuede cargarlos en el boton:\n'Abrir archivo CSV'",
        font=("Segoe UI Variable Display Semib", 18), 
        anchor="center",
        width=320
    )
    # centrar el mensaje
    mensaje_inicial_procesos.place(x=20, y=100) 

    # titulo de la subventana
    titulo_procesos = ctk.CTkLabel(subventana_procesos, text="📟  Procesos", font=("Segoe UI Variable Display Semib", 20))
    titulo_procesos.place(x=10, y=10)

    #subventana para mostrar las particiones
    subventana_particiones = ctk.CTkFrame(ventana, width=680, height=200, corner_radius=10) #subventana para mostrar las particiones
    subventana_particiones.place(x=20, y=480)
    # esto fuerza a mantener su width y height
    subventana_particiones.grid_propagate(False) 
    mostrar_particiones(Particiones) #muestra las particiones
    #titulo de la subventana
    titulo_particiones = ctk.CTkLabel(subventana_particiones, text="⌸  Particiones", font=("Segoe UI Variable Display Semib", 20))
    titulo_particiones.place(x=10, y=10)

    #subventana de cpu
    subventana_cpu = ctk.CTkFrame(ventana, width=300, height=380, corner_radius=10) #subventana para mostrar la cpu
    subventana_cpu.place(x=400, y=80)
    fila = ctk.CTkLabel(
                subventana_cpu, 
                text="CPU Libre\nNo hay ningun proceso ejecutandose",
                font=("Segoe UI Variable Display Semib", 16), 
                anchor="w",
                width=320
            )
    fila.place(x=10, y=50)
    #titulo de la subventana
    titulo_cpu = ctk.CTkLabel(subventana_cpu, text="💻  CPU", font=("Segoe UI Variable Display Semib", 20))
    titulo_cpu.place(x=10, y=10)
    
    #este es para abrir la ventana (todo tiene que estar antess 
    ventana.mainloop()
    