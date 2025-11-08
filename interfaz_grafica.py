import customtkinter as ctk #libreria para interfaz grafica custom
from tkinter import filedialog #libreria para abrir archivos
import tkinter as tk
from tkinter.scrolledtext import ScrolledText
import tkinter.font as tkFont
import lector_csv as lector #importa el modulo lector_csv.py
import procesos as pro #importa el modulo procesos.py
import simulador as s #importa el modulo simulador.py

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

    #ventana de simulacion
    subventana_simulacion = ctk.CTkFrame(ventana, width=630, height=600,corner_radius=10)
    subventana_simulacion.place(x=720,y=80)
    titulo_simulacion = ctk.CTkLabel(subventana_simulacion,text="📈 Estadisticas", font=("Segoe UI Variable Display Semib", 20))
    titulo_simulacion.place(x=10,y=10)

    # --- Configuración fácil del área de logs (ajusta este diccionario) ---
    # Cambia los valores aquí para mover/redimensionar/colorear el log sin indagar
    # en el resto del código.
    LOG_CONFIG = {
        "border_px": 0,             # grosor del borde en px (0 para sin borde)
        "border_color": "#000dff",# color del borde (hex)
        "width": 7500,               # ancho total (incluye borde)
        "height":405,              # alto total (incluye borde)
        "pos_x": 0,                # posición X relativa a subventana_simulacion
        "pos_y": 250,               # posición Y relativa a subventana_simulacion
        "inner_corner": 4,          # corner_radius del CTkFrame interior
        "inner_bg": "#00ff91"     # color de fondo del contenedor interior
    }

    border_px = LOG_CONFIG["border_px"]
    border_color = LOG_CONFIG["border_color"]
    container_w, container_h = LOG_CONFIG["width"], LOG_CONFIG["height"]
    LOG_POS_X, LOG_POS_Y = LOG_CONFIG["pos_x"], LOG_CONFIG["pos_y"]
    inner_corner = LOG_CONFIG.get("inner_corner", 4)
    inner_bg = LOG_CONFIG.get("inner_bg", "#ffffff")

    # Si el borde está desactivado (0), no creamos el frame exterior y colocamos
    # el contenedor directamente sobre la subventana. Esto permite "quitar" el borde.
    '''
    if border_px and border_px > 0:
        outer_border = tk.Frame(subventana_simulacion, bg=border_color, width=container_w, height=container_h)
        outer_border.place(x=LOG_POS_X, y=LOG_POS_Y)
        parent_for_inner = outer_border
        inner_x, inner_y = border_px, border_px
        inner_w = container_w - 2 * border_px
        inner_h = container_h - 2 * border_px
    #else:
  '''  
    parent_for_inner = subventana_simulacion
    inner_x, inner_y = LOG_POS_X, LOG_POS_Y
    inner_w = container_w
    inner_h = container_h

    # inner frame con estilo CTk (contenido del log)
    log_container = ctk.CTkFrame(
        parent_for_inner,
        width=inner_w,
        height=inner_h,
        corner_radius=inner_corner,
        fg_color=inner_bg
    )
    # colocar el inner (si hay outer_border se verá el borde)
    log_container.place(x=inner_x, y=inner_y)

    # definir la fuente que quieras
    log_font = tkFont.Font(family="Consolas", size=12)   # ejemplo: Consolas 12pt

    # al crear el Text, pásala con el argumento `font`
    log_text = tk.Text(
        log_container,
        wrap='word',
        state='disabled',
        bg='#0b1220',
        fg='#e5e7eb',
        insertbackground='#e5e7eb',
        relief='flat',
        padx=6,
        pady=6,
        font=log_font
    )

    # scrollbar (customtkinter) a la derecha del text
    scroll_vert = ctk.CTkScrollbar(log_container, orientation='vertical', command=log_text.yview)
    # empaquetar para que el tamaño se gestione automáticamente
    scroll_vert.pack(side='right', fill='y', padx=(0,4), pady=4)
    log_text.configure(yscrollcommand=scroll_vert.set)
    log_text.pack(side='left', fill='both', expand=True, padx=(4,0), pady=4)

    # configurar tags de color
    try:
        log_text.tag_config('load', foreground='#28a745')
        log_text.tag_config('free', foreground='#ff9800')
        log_text.tag_config('error', foreground='#f44336')
        log_text.tag_config('term', foreground='#9c27b0')
        log_text.tag_config('info', foreground='#e5e7eb')
    except Exception:
        pass
    class _EstadoLog:
        def __init__(self):
            self.event_last_index = 0
    interfaz_estadisticas_state = _EstadoLog()

    def append_event_log(msg: str):
        tag = 'info'
        m = msg.lower()
        if 'se carg' in m or 'se cargó' in m or 'carg' in m:
            tag = 'load'
        elif 'liber' in m or 'liberó' in m:
            tag = 'free'
        elif 'error' in m or 'inválid' in m:
            tag = 'error'
        elif 'termin' in m:
            tag = 'term'
        try:
            log_text.configure(state='normal')
            log_text.insert('end', msg + '\n', tag)
            log_text.see('end')
        finally:
            log_text.configure(state='disabled')

    def mostrar_estadisticas(tiempo,ocupadas,libres,nuevos,listos,suspendidos,terminados, events=None):
        # actualizar las estadísticas numéricas (lado izquierdo)
        texto1 = (f'⌛ Tiempo total: {tiempo} segundos\n\n'
         f'Particiones Ocupadas: {ocupadas}\n'
         f'Particiones Libres: {libres}\n'
         f'Procesos Nuevos: {nuevos}\n'
         f'Procesos Listos: {listos}\n'
         f'Procesos Suspendidos: {suspendidos}\n'
         f'Procesos Terminados: {terminados}\n'
         )
        estadisticas_simulacion1 = ctk.CTkLabel(
            subventana_simulacion,
            text = texto1,
            font = ("Segoe UI Variable Display Semib", 20),
            anchor="w",
            width=300
        )
        estadisticas_simulacion1.place(x=10, y=60)

        if events:
            for e in events:
                append_event_log(f"TS={tiempo} {e}")

        eventos_global = getattr(pro, 'eventos', None)
        if isinstance(eventos_global, list):
            last_idx = interfaz_estadisticas_state.event_last_index
            for e in eventos_global[last_idx:]:
                append_event_log(str(e))
            interfaz_estadisticas_state.event_last_index = len(eventos_global)

    #boton para iniciar la simulacion
    def boton_simular():
        if pro.listaProcesos:
            boton_abrir.configure(state="disabled")
            boton_simular.configure(state="disabled")
        # Antes de iniciar, asegúrate de que haya procesos cargados
        if not pro.listaProcesos:
            print("Error: No hay procesos cargados para simular.")
            return

        # Llama a la función de inicio de la simulación, pasándole la ventana y las funciones de actualización
        s.simulador(
            ventana, 
            mostrar_cpu, 
            mostrar_particiones, 
            mostrar_procesos,
            mostrar_estadisticas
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
    
    #boton para pausar la simulacion
    def boton_pausar():
        s.pausar()
    boton_pausar = ctk.CTkButton(ventana, text="⏸️ Pausar Simulacion",command=boton_pausar,font=("Segoe UI Variable Display Semib", 18),width=190,height=50)
    boton_pausar.place(x=720, y=20)
    
    #boton para reanudar la simulacion
    def boton_reanudar():
        s.reanudar()
    boton_pausar = ctk.CTkButton(ventana, text="▶️ Reanudar Simulacion",command=boton_reanudar,font=("Segoe UI Variable Display Semib", 18),width=190,height=50)
    boton_pausar.place(x=928, y=20)
    
    #boton para reiniciar todo
    def boton_reiniciar():
        #habilitar los botones
        boton_abrir.configure(state="enabled")
        boton_simular.configure(state="enabled")
        #limpiar subventanas
        for widget in subventana_simulacion.winfo_children():
            if widget != titulo_simulacion:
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
        s.reiniciar(ventana)
    boton_reiniciar = ctk.CTkButton(ventana, text="🔄 Reiniciar Todo",command=boton_reiniciar,font=("Segoe UI Variable Display Semib", 18),width=190,height=50)
    boton_reiniciar.place(x=1160, y=20)
    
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
    