import customtkinter as ctk
from tkinter import filedialog
import lector_csv as lector
import procesos as pro
import simulador as s

# Variables globales
texto_tiempo = None
logs = None
viejos_logs = []

def iniciar_interfaz(Particiones,resource_path):
    ctk.set_appearance_mode("system")
    ctk.set_default_color_theme(resource_path("lavender.json"))
    ventana = ctk.CTk()
    ventana.title("Simulador del Equipo KernelCrew")
    ventana.geometry("1024x680")
    ventana.after(1, lambda: ventana.state('zoomed'))

    #hacer que la ventana principal sea escalable
    ventana.grid_rowconfigure(0, weight=1) #fila 0
    ventana.grid_columnconfigure(0, weight=2) #columna 0
    ventana.grid_rowconfigure(1, weight=7) #fila 1
    ventana.grid_columnconfigure(1, weight=1) #columna 1
    ventana.grid_rowconfigure(2, weight=2) #fila 2
    ventana.grid_columnconfigure(2, weight=7) #columna 2
    
    #FUNCIONES PARA MOSTRAR LOS DATOS
    #-------------------------------------------------------------------#
    #procesos
    def mostrar_procesos(listaProcesos):
        # Limpiar los widgets antiguos menos el título
        for widget in subventana_procesos.winfo_children():
            if widget != titulo_procesos:
                widget.destroy()

        encabezados = ["ID", "Tamaño", "Arribo", "Irrupción", "Estado"]
        for col, texto_encabezado in enumerate(encabezados):
            encabezado_label = ctk.CTkLabel(
                subventana_procesos,
                text=texto_encabezado,
                font=("Segoe UI Variable Display Semib", 18, "bold"),
                anchor="center"
            )
            encabezado_label.grid(row=1, column=col, padx=2, pady=2, sticky="nsew")
            subventana_procesos.grid_columnconfigure(col, weight=1)  # Esto mantiene la cuadrícula adaptativa

        # Mostrar cada proceso en su propia fila (a partir de la fila 2)
        for i, proceso in enumerate(listaProcesos):
            row_index = i + 2
            datos_proceso = [
                proceso.idproceso,
                f"{proceso.tamaño}K",
                proceso.tiempoArribo,
                proceso.tiempoIrrupcion,
                proceso.estado
            ]
            subventana_procesos.grid_rowconfigure(row_index, weight=1)  # Cada fila se escala
            for col, dato in enumerate(datos_proceso):
                datos_label = ctk.CTkLabel(
                    subventana_procesos,
                    text=str(dato),
                    font=("Segoe UI Variable Display Semib", 16),
                    anchor="center"
                )
                datos_label.grid(row=row_index, column=col, padx=2, pady=2, sticky="nsew")
                subventana_procesos.grid_columnconfigure(col, weight=1)
    #-------------------------------------------------------------------#
    #particiones
    def mostrar_particiones(particiones):
        # Limpiar el contenido anterior (excepto el título)
        for widget in subventana_particiones.winfo_children():
            if widget not in [titulo_particiones]:
                widget.destroy()
                
        # Frame scrollable para las particiones
        scroll_frame = ctk.CTkFrame(subventana_particiones,width=100,height=120)
        scroll_frame.grid_propagate(False)
        
        # Coloca el scrollable frame en la celda del subventana_particiones (Fila 1)
        subventana_particiones.grid_rowconfigure(1, weight=1) # Asegurar que la fila de contenido se expanda
        scroll_frame.grid(row=1, column=0, padx=15, pady=(0, 10), sticky="nsew")

        # Configuración de las columnas para la tabla de particiones
        scroll_frame.grid_columnconfigure((0, 1, 2, 3, 4, 5), weight=1) #6 columnas
        encabezados = ["ID", "Dir. Comienzo","Tamaño", "Proceso cargado", "Frag. Interna","Estado"]
        
        # Encabezados
        for col, texto_encabezados in enumerate(encabezados):
            encabezados_label = ctk.CTkLabel(
                scroll_frame,
                text=texto_encabezados,
                font=("Segoe UI Variable Display Semib", 16, "bold"),
                anchor="center"
            )
            encabezados_label.grid(row=0, column=col, padx=5, pady=5, sticky="nsew")
            
        # Datos de las particiones (a partir de la fila 1)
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
            for col, dato in enumerate(datos_particion):
                datos_label = ctk.CTkLabel(
                    scroll_frame,
                    text=str(dato),
                    font=("Segoe UI Variable Display Semib", 16),
                    anchor="center" 
                )
                datos_label.grid(row=row_index, column=col, padx=5, pady=1, sticky="nsew")
    #-------------------------------------------------------------------#
    #cpu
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
                font=("Segoe UI Variable Display Semib", 20), 
                anchor="w",
                width=320,
                justify="left"
            )
            fila.place(x=10, y=50)
        elif not proceso_cpu:
            fila = ctk.CTkLabel(
                subventana_cpu, 
                text="CPU Libre\nNo hay ningun proceso\nejecutandose",
                font=("Segoe UI Variable Display Semib", 18), 
            )
            fila.grid(row=1, column=0, sticky="new")
    #-------------------------------------------------------------------#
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
        global subventana_estadisticas_finales
        subventana_estadisticas_finales.insert(index="end",text=f"Estadisticas finales\n")
        for dato in lista:
            subventana_estadisticas_finales.insert(index="end",text=f"\n{dato}")
    
    #BOTONES
    #-------------------------------------------------------------------#
    #boton para abrir archivo
    def boton_abrir():
        rutaArchivo = filedialog.askopenfilename(title="abrir archivo", filetypes=[("Archivos CSV", "*.csv")]) #title es para el titulo de la ventana, filetypes es para filtrar los tipos de archivos
        if rutaArchivo:
            filasProcesos = lector.lector_csv(rutaArchivo) #lista de procesos leidos del archivo csv
            pro.cargar_procesos(filasProcesos) #llama a la funcion de procesos para cargarlos
            mostrar_procesos(pro.listaProcesos)
            
    boton_abrir = ctk.CTkButton(
        ventana,
        width=200,
        height=50,
        text="📁  Abrir archivo CSV",
        command=boton_abrir, #se pone la funcion sin parentesis para que no se ejecute al iniciar la ventana
        font=("Segoe UI Variable Display Semib", 18)
        )
    boton_abrir.grid(row=0,column=0, padx=10, pady=5,sticky="w")
    #-------------------------------------------------------------------#
    #boton simular
    def boton_simular():
        global texto_tiempo, logs, subventana_estadisticas_finales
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
            font=("Segoe UI Variable Display Semib", 20),
            text=texto,
            )
        texto_tiempo.grid(row=1,column=0,sticky="nsew",padx=10,pady=10)
        #subventana de logs
        logs = ctk.CTkTextbox(
            subventana_estadisticas,
            font=("Segoe UI Variable Display Semib", 20)
            )
        logs.grid(row=2,column=0,sticky="nsew",padx=10,pady=10)
        subventana_estadisticas_finales = ctk.CTkTextbox(
            subventana_estadisticas,
            font=("Segoe UI Variable Display Semib", 20)
            )
        subventana_estadisticas_finales.grid(row=3,column=0,sticky="nsew",padx=10,pady=10)
        
        
        # llama a la funcion de inicio de la simulacion
        s.simulador(
            ventana, 
            mostrar_cpu, 
            mostrar_particiones, 
            mostrar_procesos,
            mostrar_estadisticas,
            estadisticas_finales
        )
    
    boton_simular = ctk.CTkButton(
        ventana,
        width=200,
        height=50,
        text="🚀 Iniciar Simulacion",
        command=boton_simular, #se pone la funcion sin parentesis para que no se ejecute al iniciar la ventana
        font=("Segoe UI Variable Display Semib", 18)
    )
    boton_simular.grid(row=0,column=1, padx=10, pady=5,sticky="w")
    #-------------------------------------------------------------------#
    #boton reiniciar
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
            text="\nNo hay ningun proceso.\nPuede cargarlos en el boton:\n'Abrir archivo CSV'",
            font=("Segoe UI Variable Display Semib", 18), 
            anchor="center",
        )
        #subventana de procesos
        crear_subventana_procesos()
        #reinicio la lista de logs
        global viejos_logs
        viejos_logs.clear()
        #reinicio global
        s.reiniciar(ventana)
        
    boton_reiniciar = ctk.CTkButton(
        ventana,
        width=200,
        height=50,
        text="🔄  Reiniciar todo",
        command=boton_reiniciar, #se pone la funcion sin parentesis para que no se ejecute al iniciar la ventana
        font=("Segoe UI Variable Display Semib", 18)
    )
    boton_reiniciar.grid(row=0,column=2, padx=10, pady=5,sticky="w")
    
    #SUBVENTANAS
    #-------------------------------------------------------------------#
    #subventana de procesos
    def crear_subventana_procesos():
        global subventana_procesos, titulo_procesos
        subventana_procesos = ctk.CTkScrollableFrame(ventana)
        subventana_procesos.grid(row=1, column=0, sticky="nsew", padx=(10,5), pady=5)
        subventana_procesos.grid_columnconfigure(0, weight=1)
        subventana_procesos.grid_rowconfigure(0, weight=1)
        # titulo, no se destruye al refrescar la tabla
        titulo_procesos = ctk.CTkLabel(
            subventana_procesos,
            text="📟 Procesos",
            font=("Segoe UI Variable Display Semib", 20),
            anchor="w"
        )
        titulo_procesos.grid(row=0, column=0, columnspan=5, sticky="nsew", pady=5)
        # mensaje inicial
        mensaje_inicial_procesos = ctk.CTkLabel(
            subventana_procesos, 
            text="\nNo hay ningun proceso.\nPuede cargarlos en el boton:\n'Abrir archivo CSV'",
            font=("Segoe UI Variable Display Semib", 18),
            anchor="center",
        )
        # colocar el mensaje
        mensaje_inicial_procesos.grid(row=1, column=0, sticky="nsew")
    crear_subventana_procesos()
    #-------------------------------------------------------------------#
    #subventana cpu
    global subventana_cpu, titulo_cpu
    subventana_cpu = ctk.CTkFrame(ventana)
    subventana_cpu.grid(row=1, column=1, sticky="nsew", padx=10, pady=5)
    #configuracion de columnas de esta subventana
    subventana_cpu.grid_columnconfigure(0, weight=1)
    subventana_cpu.grid_rowconfigure(0, weight=1)
    subventana_cpu.grid_rowconfigure(1, weight=9)
    #titulo
    titulo_cpu = ctk.CTkLabel(
        subventana_cpu,
        text="💻  CPU",
        font=("Segoe UI Variable Display Semib", 20),
    )
    titulo_cpu.grid(row=0, column=0, sticky="nw",padx=10, pady=15)
    #mensaje inicial
    mensaje_inicial_cpu = ctk.CTkLabel(
        subventana_cpu, 
        text="CPU Libre\nNo hay ningun proceso\nejecutandose",
        font=("Segoe UI Variable Display Semib", 18),
    )
    mensaje_inicial_cpu.grid(row=1, column=0, sticky="new")
    
    #-------------------------------------------------------------------#
    #subventana Particiones
    subventana_particiones = ctk.CTkFrame(ventana) 
    subventana_particiones.grid(row=2, column=0, columnspan=2, padx=10, pady=(10,15), sticky="nsew")
    subventana_particiones.grid_columnconfigure(0, weight=1) 
    subventana_particiones.grid_rowconfigure(1, weight=1)
    titulo_particiones = ctk.CTkLabel(
        subventana_particiones, 
        text="⌸ Particiones", 
        font=("Segoe UI Variable Display Semib", 20)
        )
    titulo_particiones.grid(row=0, column=0, padx=5, pady=10, sticky="w")
    mostrar_particiones(Particiones)
    #-------------------------------------------------------------------#
    #subventana estadisticas
    global subventana_estadisticas, titulo_estadisticas
    subventana_estadisticas = ctk.CTkFrame(ventana)
    subventana_estadisticas.grid(row=1,column=2,rowspan=2,sticky="nsew",padx=10,pady=(5,15))
    subventana_estadisticas.grid_columnconfigure(0,weight=10)
    subventana_estadisticas.grid_rowconfigure(0,weight=1)
    subventana_estadisticas.grid_rowconfigure(1,weight=1)
    subventana_estadisticas.grid_rowconfigure(2,weight=1)
    subventana_estadisticas.grid_rowconfigure(3,weight=1)
    subventana_estadisticas.grid_propagate(False)
    titulo_estadisticas = ctk.CTkLabel(
        subventana_estadisticas,
        text="📈 Estadisticas",
        font=("Segoe UI Variable Display Semib", 20)
    )
    titulo_estadisticas.grid(row=0,column=0,sticky="nw",padx=10,pady=10)
    
    ventana.mainloop()