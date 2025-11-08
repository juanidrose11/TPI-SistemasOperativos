# modulo main
import builtins
_orig_print = builtins.print

def _capture_print(*args, **kwargs):
	# Llamar al print original
	_orig_print(*args, **kwargs)
	# Además intentar guardar el mensaje en procesos.eventos para que la UI lo muestre
	try:
		import procesos as pro
		sep = kwargs.get('sep', ' ')
		end = kwargs.get('end', '\n')
		msg = sep.join(str(a) for a in args)
		# no incluir doble newline
		if end != '\n':
			msg = msg + end
		try:
			pro.eventos.append(msg)
		except Exception:
			pass
	except Exception:
		# Si no se puede, no interrumpimos
		pass

# parchear print globalmente para capturar mensajes al inicio del programa
builtins.print = _capture_print

import memoria
import interfaz_grafica

# INICIO DEL PROGRAMA
memoria.cargar_particiones()  # crea las particiones
interfaz_grafica.iniciar_interfaz(memoria.Particiones)