"""Interfaz gráfica (tkinter) del sistema experto de hábitos saludables"""
import re
import sys
import tkinter as tk
from tkinter import ttk, messagebox

from motor_inferencia import (
    crear_estado_sistema,
    registrar_hecho,
    comparar_valores,
    encadenamiento_adelante,
    encadenamiento_atras,
)
from ontologia import ONTOLOGIA, OBJETIVOS_BACKWARD
from reglas import BASE_REGLAS
import textos as T

# Tema
BG = '#ffffff'
TXT = '#111111'
MUTED = '#767676'
LINE = '#e5e5e5'
HOVER = '#333333'
ERROR = '#b3261e'

COL = 560      # ancho de la columna central
WRAP = 500     # ancho máximo del texto

if sys.platform.startswith('win'):
    FUENTE = 'Segoe UI'
elif sys.platform == 'darwin':
    FUENTE = 'Helvetica Neue'
else:
    FUENTE = 'DejaVu Sans'


def fuente(tam, negrita=False):
    return (FUENTE, tam, 'bold') if negrita else (FUENTE, tam)


REGLAS_POR_ID = {r['id']: r for r in BASE_REGLAS}


class ConsultaCancelada(Exception):
    """Se lanza si el usuario cierra la ventana a media consulta."""

# Utilidades
def limpiar_pregunta(texto):
    """Quita '(s/n): ' y similares del texto de la ontología."""
    t = re.sub(r'\s*\((?:s/n|M\s*/\s*F)\)\s*:?\s*$', '', texto.strip())
    t = t.rstrip(': ').strip()
    if t.startswith('¿') and not t.endswith('?'):
        t += '?'
    return t


def aplica(meta, respuestas):
    """True si se cumplen las precondiciones de una pregunta."""
    for pre in meta.get('precondiciones', []):
        actual = respuestas.get(pre['hecho'])
        if actual is None or not comparar_valores(actual, pre['operador'], pre['valor']):
            return False
    return True


def _solo_digitos(texto):
    return texto == '' or (texto.isdigit() and len(texto) <= 4)


def _solo_decimal(texto):
    """Acepta enteros o decimales (punto o coma) con máximo 2 decimales."""
    return re.fullmatch(r'\d{0,6}([.,]\d{0,2})?', texto) is not None


# Widgets planos
class Boton(tk.Label):
    """Botón plano (igual en Windows, macOS y Linux)."""

    def __init__(self, master, texto, comando, primario=False):
        self.primario = primario
        self.comando = comando
        super().__init__(
            master, text=texto, font=fuente(11), padx=28, pady=11, cursor='hand2',
            bg=TXT if primario else BG, fg=BG if primario else TXT,
            highlightthickness=1, highlightbackground=TXT if primario else LINE)
        self.bind('<Button-1>', lambda e: self.comando())
        self.bind('<Enter>', self._entra)
        self.bind('<Leave>', self._sale)

    def _entra(self, _e):
        if self.primario:
            self.config(bg=HOVER)
        else:
            self.config(highlightbackground=TXT)

    def _sale(self, _e):
        if self.primario:
            self.config(bg=TXT)
        else:
            self.config(highlightbackground=LINE)


def enlace(master, texto, comando):
    lbl = tk.Label(master, text=texto, bg=BG, fg=MUTED, cursor='hand2',
                   font=(FUENTE, 10, 'underline'))
    lbl.bind('<Button-1>', lambda e: comando())
    lbl.bind('<Enter>', lambda e: lbl.config(fg=TXT))
    lbl.bind('<Leave>', lambda e: lbl.config(fg=MUTED))
    return lbl


def linea(master, pady=0):
    tk.Frame(master, height=1, bg=LINE).pack(fill='x', pady=pady)


def columna(master):
    """Columna central de ancho fijo; todo lo que se agregue queda centrado."""
    col = tk.Frame(master, bg=BG)
    col.pack(anchor='n', pady=0)
    tk.Frame(col, width=COL, height=0, bg=BG).pack()   # fija el ancho
    return col


def aviso(master, texto):
    caja = tk.Frame(master, bg=BG, highlightthickness=1, highlightbackground=LINE)
    tk.Label(caja, text=texto, bg=BG, fg=MUTED, font=fuente(10), wraplength=WRAP - 30,
             justify='center').pack(padx=18, pady=14)
    return caja


class Entrada:
    """Widget de respuesta generado a partir del 'tipo' de la ontología."""

    def __init__(self, master, clave, meta, al_cambiar=None):
        self.clave, self.meta = clave, meta
        self.var = tk.StringVar()
        self.frame = tk.Frame(master, bg=BG)
        self.tope = T.LIMITES.get(clave, T.LIMITE_DEFECTO)
        self.minimo = T.MINIMOS.get(clave, 0)
        tipo = meta['tipo']

        if tipo == 'bool':
            self._selector([('Sí', 'si'), ('No', 'no')])
        elif tipo == 'opcion':
            etiquetas = T.OPCIONES.get(clave, {})
            self._selector([(etiquetas.get(op, op), op) for op in meta['opciones']])
        elif tipo == 'int':
            self._contador(master)
        elif tipo == 'float':
            self._decimal(master)

        if al_cambiar:
            self.var.trace_add('write', lambda *_: al_cambiar())

    def _selector(self, opciones):
        """Opciones tipo píldora: la elegida se rellena de negro."""
        botones = []

        def pintar(*_):
            for lbl, val in botones:
                activo = self.var.get() == val
                lbl.config(bg=TXT if activo else BG, fg=BG if activo else TXT,
                           highlightbackground=TXT if activo else LINE)

        for texto, valor in opciones:
            lbl = tk.Label(self.frame, text=texto, font=fuente(11), padx=30, pady=9,
                           cursor='hand2', bg=BG, fg=TXT,
                           highlightthickness=1, highlightbackground=LINE)
            lbl.pack(side='left', padx=5)
            lbl.bind('<Button-1>', lambda e, v=valor: self.var.set(v))
            botones.append((lbl, valor))
        self.var.trace_add('write', pintar)

    def _contador(self, master):
        """Campo numérico con botones − y +."""
        def cambiar(d):
            s = self.var.get().strip()
            n = int(s) if s else 0
            self.var.set(str(max(0, min(self.tope, n + d))))

        def paso(texto, d):
            lbl = tk.Label(self.frame, text=texto, font=fuente(16), width=2, cursor='hand2',
                           bg=BG, fg=MUTED)
            lbl.bind('<Button-1>', lambda e: cambiar(d))
            lbl.bind('<Enter>', lambda e: lbl.config(fg=TXT))
            lbl.bind('<Leave>', lambda e: lbl.config(fg=MUTED))
            return lbl

        paso('−', -1).pack(side='left')
        tk.Entry(self.frame, textvariable=self.var, width=5, justify='center', font=fuente(16),
                 relief='flat', bg=BG, fg=TXT, insertbackground=TXT,
                 highlightthickness=1, highlightbackground=LINE, highlightcolor=TXT,
                 validate='key', validatecommand=(master.register(_solo_digitos), '%P')
                 ).pack(side='left', ipady=6, padx=4)
        paso('+', 1).pack(side='left')
        tk.Label(self.frame, text=f'máx. {self.tope}', font=fuente(9), bg=BG,
                 fg=MUTED).pack(side='left', padx=(10, 0))

    def _decimal(self, master):
        """Campo decimal con su unidad (kg, ml...)."""
        tk.Entry(self.frame, textvariable=self.var, width=8, justify='center', font=fuente(16),
                 relief='flat', bg=BG, fg=TXT, insertbackground=TXT,
                 highlightthickness=1, highlightbackground=LINE, highlightcolor=TXT,
                 validate='key', validatecommand=(master.register(_solo_decimal), '%P')
                 ).pack(side='left', ipady=6)
        unidad = T.UNIDADES.get(self.clave, '')
        tk.Label(self.frame, text=f'{unidad}  ·  entre {self.minimo:g} y {self.tope:g}',
                 font=fuente(9), bg=BG, fg=MUTED).pack(side='left', padx=(10, 0))

    def leer(self):
        s = self.var.get().strip()
        if s == '':
            return None
        tipo = self.meta['tipo']
        if tipo == 'bool':
            return s == 'si'
        if tipo == 'int':
            return int(s)
        if tipo == 'float':
            try:
                return float(s.replace(',', '.'))
            except ValueError:
                return None
        return s


class ScrollFrame(ttk.Frame):
    """Contenedor con barra de desplazamiento vertical delgada."""

    def __init__(self, master):
        super().__init__(master)
        self.canvas = tk.Canvas(self, highlightthickness=0, bg=BG)
        sb = ttk.Scrollbar(self, orient='vertical', command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=sb.set)
        sb.pack(side='right', fill='y')
        self.canvas.pack(side='left', fill='both', expand=True)
        self.interior = tk.Frame(self.canvas, bg=BG)
        self._win = self.canvas.create_window((0, 0), window=self.interior, anchor='nw')
        self.interior.bind(
            '<Configure>', lambda e: self.canvas.configure(scrollregion=self.canvas.bbox('all')))
        self.canvas.bind(
            '<Configure>', lambda e: self.canvas.itemconfigure(self._win, width=e.width))
        self.canvas.bind('<Enter>', self._activar)
        self.canvas.bind('<Leave>', self._desactivar)

    def _activar(self, _e):
        self.canvas.bind_all('<MouseWheel>', self._rueda)
        self.canvas.bind_all('<Button-4>', self._rueda)
        self.canvas.bind_all('<Button-5>', self._rueda)

    def _desactivar(self, _e):
        try:
            for ev in ('<MouseWheel>', '<Button-4>', '<Button-5>'):
                self.canvas.unbind_all(ev)
        except tk.TclError:
            pass

    def _rueda(self, e):
        if getattr(e, 'num', 0) == 4:
            d = -1
        elif getattr(e, 'num', 0) == 5:
            d = 1
        else:
            d = -1 if e.delta > 0 else 1
        self.canvas.yview_scroll(d, 'units')

    def destroy(self):
        self._desactivar(None)
        super().destroy()


def tarjeta(master, clave, regla_id):
    """Tarjeta de recomendación con explicación desplegable."""
    rec = T.RECOMENDACIONES[clave]
    niv = T.NIVELES[rec['nivel']]
    ext = tk.Frame(master, bg=niv['bg'], highlightthickness=1, highlightbackground=niv['borde'])
    interior = tk.Frame(ext, bg=niv['bg'])
    interior.pack(padx=26, pady=20)

    tk.Label(interior, text=niv['etiqueta'], bg=niv['bg'], fg=niv['texto'],
             font=fuente(9, True)).pack()
    tk.Label(interior, text=rec['titulo'], bg=niv['bg'], fg=TXT, font=fuente(13, True),
             wraplength=WRAP - 60, justify='center').pack(pady=(6, 8))
    tk.Label(interior, text=rec['texto'], bg=niv['bg'], fg=TXT, font=fuente(11),
             wraplength=WRAP - 60, justify='center').pack()

    regla = REGLAS_POR_ID.get(regla_id, {})
    detalle = tk.Label(
        interior, bg=niv['bg'], fg=MUTED, font=fuente(10), wraplength=WRAP - 60, justify='center',
        text=(f"Regla {regla_id}: {regla.get('justificacion', 'sin justificación registrada')}\n"
              'Esta conclusión se obtuvo a partir de las respuestas que usted dio.'))
    vinculo = tk.Label(interior, text='¿Por qué me recomiendan esto?', bg=niv['bg'], fg=MUTED,
                       cursor='hand2', font=(FUENTE, 10, 'underline'))
    vinculo.pack(pady=(14, 0))
    vinculo.bind('<Enter>', lambda e: vinculo.config(fg=TXT))
    vinculo.bind('<Leave>', lambda e: vinculo.config(fg=MUTED))

    def alternar(_e=None):
        if detalle.winfo_ismapped():
            detalle.pack_forget()
            vinculo.config(text='¿Por qué me recomiendan esto?')
        else:
            detalle.pack(pady=(8, 0))
            vinculo.config(text='Ocultar explicación')

    vinculo.bind('<Button-1>', alternar)
    return ext


# Pantallas
class PaginaBienvenida(ttk.Frame):
    def __init__(self, master, app):
        super().__init__(master)
        centro = tk.Frame(self, bg=BG)
        centro.place(relx=0.5, rely=0.46, anchor='center')
        tk.Label(centro, text='Planificación de Hábitos Saludables', bg=BG, fg=TXT,
                 font=fuente(28)).pack()
        tk.Label(centro, text='Orientación sobre tabaco, alcohol e hidratación', bg=BG, fg=MUTED,
                 font=fuente(12)).pack(pady=(6, 28))
        tk.Label(centro, text=T.BIENVENIDA, bg=BG, fg=TXT, font=fuente(11), wraplength=WRAP,
                 justify='center').pack()
        aviso(centro, T.AVISO).pack(fill='x', pady=28)
        Boton(centro, 'Entiendo y quiero continuar', app.iniciar, primario=True).pack()
        tk.Label(centro, text=T.PRIVACIDAD, bg=BG, fg=MUTED, font=fuente(9)).pack(pady=(18, 0))


class PaginaSeccion(ttk.Frame):
    """Una sección completa del cuestionario en una sola pantalla."""

    def __init__(self, master, app, dominio, claves, paso, total):
        super().__init__(master, padding=(24, 30, 24, 20))
        self.app, self.claves = app, claves
        self.filas, self.entradas, self.visibles = {}, {}, []
        self._empaquetado = False

        titulo, desc = T.SECCIONES.get(dominio, (dominio, ''))
        ttk.Label(self, text=f'PASO {paso} DE {total}', style='Etiqueta.TLabel').pack()
        ttk.Label(self, text=titulo, style='Titulo.TLabel').pack(pady=(8, 6))
        if desc:
            ttk.Label(self, text=desc, style='Muted.TLabel', wraplength=WRAP,
                      justify='center').pack(pady=(0, 6))

        # Botones y mensaje de error fijos abajo
        barra = tk.Frame(self, bg=BG)
        barra.pack(side='bottom', pady=(10, 0))
        self.lbl_error = ttk.Label(self, text='', style='Error.TLabel', wraplength=WRAP,
                                   justify='center')
        self.lbl_error.pack(side='bottom', pady=(8, 0))
        if paso > 1:
            Boton(barra, 'Anterior', app.anterior).pack(side='left', padx=6)
        Boton(barra, 'Ver resultados' if paso == total else 'Siguiente', app.siguiente,
              primario=True).pack(side='left', padx=6)

        # Preguntas en área desplazable
        sf = ScrollFrame(self)
        sf.pack(fill='both', expand=True, pady=(10, 0))
        col = columna(sf.interior)
        for clave in claves:
            meta = ONTOLOGIA[clave]
            fila = tk.Frame(col, bg=BG)
            fila.pack(fill='x')
            tk.Label(fila, text=limpiar_pregunta(meta['pregunta']), bg=BG, fg=TXT,
                     font=fuente(13), wraplength=WRAP, justify='center').pack(pady=(16, 9))
            entrada = Entrada(fila, clave, meta, al_cambiar=app.recalcular)
            entrada.frame.pack()
            if clave in T.AYUDAS:
                etiqueta = T.AYUDAS_ETIQUETA.get(clave, 'Ayuda')
                enlace(fila, etiqueta,
                       lambda c=clave: messagebox.showinfo('Ayuda', T.AYUDAS[c])
                       ).pack(pady=(7, 0))
            linea(fila, pady=(16, 0))
            self.filas[clave], self.entradas[clave] = fila, entrada

    def aplicar(self, respuestas):
        """Muestra/oculta preguntas según precondiciones y lee los valores."""
        nuevos = []
        for clave in self.claves:
            if aplica(ONTOLOGIA[clave], respuestas):
                nuevos.append(clave)
                respuestas[clave] = self.entradas[clave].leer()
            else:
                respuestas[clave] = None
        if nuevos != self.visibles or not self._empaquetado:
            # Solo se reempaqueta cuando cambia qué preguntas se muestran
            for fila in self.filas.values():
                fila.pack_forget()
            for clave in nuevos:
                self.filas[clave].pack(fill='x')
            self._empaquetado = True
        self.visibles = nuevos

    def validar(self, respuestas):
        for clave in self.visibles:
            valor = respuestas[clave]
            if valor is None:
                return f'Falta responder: {limpiar_pregunta(ONTOLOGIA[clave]["pregunta"])}'
            if ONTOLOGIA[clave]['tipo'] in ('int', 'float'):
                e = self.entradas[clave]
                if valor < e.minimo or valor > e.tope:
                    return (f'Revise esta respuesta: {limpiar_pregunta(ONTOLOGIA[clave]["pregunta"])} '
                            f'(el valor debe estar entre {e.minimo:g} y {e.tope:g}).')
        if ('bebidas_en_2h' in self.visibles and 'bebidas_semana' in self.visibles
                and respuestas['bebidas_en_2h'] > respuestas['bebidas_semana']):
            return ('Las bebidas consumidas en 2 horas no pueden ser más que el '
                    'total de bebidas por semana. Revise ambos datos.')
        return None

    def mostrar_error(self, texto):
        self.lbl_error.config(text=texto)


class PaginaResultados(ttk.Frame):
    def __init__(self, master, app):
        super().__init__(master)
        mt = app.estado['memoria_trabajo']

        # Botones fijos abajo
        barra = tk.Frame(self, bg=BG)
        barra.pack(side='bottom', fill='x')
        linea(barra)
        botones = tk.Frame(barra, bg=BG)
        botones.pack(pady=14)
        Boton(botones, 'Nueva consulta', lambda: app.after(0, app.nueva_consulta),
              primario=True).pack(side='left', padx=6)
        Boton(botones, 'Ver explicación', app.abrir_modo_experto).pack(side='left', padx=6)

        sf = ScrollFrame(self)
        sf.pack(fill='both', expand=True)
        col = columna(sf.interior)

        tk.Label(col, text='Resultados', bg=BG, fg=TXT, font=fuente(26)).pack(pady=(36, 18))
        aviso(col, T.AVISO).pack(fill='x')

        self._titulo(col, 'RECOMENDACIONES')
        activas = [c for c in OBJETIVOS_BACKWARD if mt.get(c, {}).get('valor') is True]
        activas.sort(key=lambda c: T.ORDEN_NIVEL[T.RECOMENDACIONES[c]['nivel']])
        if not activas:
            sin, niv = T.SIN_RECOMENDACIONES, T.NIVELES['ok']
            caja = tk.Frame(col, bg=niv['bg'], highlightthickness=1,
                            highlightbackground=niv['borde'])
            tk.Label(caja, text=niv['etiqueta'], bg=niv['bg'], fg=niv['texto'],
                     font=fuente(9, True)).pack(pady=(20, 0))
            tk.Label(caja, text=sin['titulo'], bg=niv['bg'], fg=TXT, font=fuente(13, True),
                     wraplength=WRAP - 60, justify='center').pack(padx=26, pady=(6, 8))
            tk.Label(caja, text=sin['texto'], bg=niv['bg'], fg=TXT, font=fuente(11),
                     wraplength=WRAP - 60, justify='center').pack(padx=26, pady=(0, 20))
            caja.pack(fill='x')
        for clave in activas:
            tarjeta(col, clave, mt[clave]['regla_id']).pack(fill='x', pady=6)

        self._titulo(col, 'INDICADORES')
        for clave, etiqueta in T.INDICADORES:
            if clave not in mt:
                continue
            valor = mt[clave]['valor']
            nivel = T.nivel_indicador(clave, valor)
            fila = tk.Frame(col, bg=BG)
            fila.pack(fill='x')
            interno = tk.Frame(fila, bg=BG)
            interno.pack(fill='x', pady=11)
            tk.Label(interno, text=etiqueta, bg=BG, fg=TXT, font=fuente(11)).pack(side='left')
            tk.Label(interno, text=T.formatear_valor(clave, valor), bg=BG, fg=TXT,
                     font=fuente(11, True)).pack(side='right')
            if nivel is not None:
                tk.Label(interno, text='●  ' + T.NIVEL_TEXTO[nivel], bg=BG,
                         fg=T.NIVEL_COLOR[nivel], font=fuente(9)).pack(side='right', padx=16)
            linea(fila)

        tk.Label(col, text=T.AVISO, bg=BG, fg=MUTED, font=fuente(9), wraplength=WRAP,
                 justify='center').pack(pady=(28, 32))

    @staticmethod
    def _titulo(col, texto):
        tk.Label(col, text=texto, bg=BG, fg=MUTED, font=fuente(9, True)).pack(pady=(34, 12))


# Aplicación
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Planificación de Hábitos Saludables')
        self.geometry('860x780')
        self.minsize(680, 580)
        self.configure(bg=BG)
        self._estilos()
        self.protocol('WM_DELETE_WINDOW', self.cerrar)
        self.contenedor = ttk.Frame(self)
        self.contenedor.pack(fill='both', expand=True)
        self.actual = None
        self.esperando = False
        self._espera = None
        self.nueva_consulta()

    def _estilos(self):
        s = ttk.Style(self)
        try:
            s.theme_use('clam')
        except tk.TclError:
            pass
        s.configure('.', background=BG, foreground=TXT, font=fuente(11))
        s.configure('Titulo.TLabel', font=fuente(26))
        s.configure('Etiqueta.TLabel', font=fuente(9, True), foreground=MUTED)
        s.configure('Muted.TLabel', foreground=MUTED)
        s.configure('Error.TLabel', foreground=ERROR, font=fuente(10))
        
        # Barra de desplazamiento
        try:
            s.layout('Vertical.TScrollbar', [('Vertical.Scrollbar.trough', {
                'sticky': 'ns',
                'children': [('Vertical.Scrollbar.thumb', {'expand': '1', 'sticky': 'nswe'})]})])
            s.configure('Vertical.TScrollbar', background='#e2e2e2', troughcolor=BG,
                        bordercolor=BG, lightcolor='#e2e2e2', darkcolor='#e2e2e2', width=6)
            s.map('Vertical.TScrollbar', background=[('active', '#b5b5b5')])
        except tk.TclError:
            pass
        # Tablas del modo experto
        s.configure('Treeview', rowheight=28, fieldbackground=BG, borderwidth=0)
        s.configure('Treeview.Heading', font=fuente(10, True), background=BG, relief='flat')
        s.configure('TNotebook', background=BG, borderwidth=0)
        s.configure('TNotebook.Tab', padding=(16, 8), background=BG)

    # navegación
    def mostrar(self, frame):
        if self.actual is not None:
            self.actual.pack_forget()
        frame.pack(fill='both', expand=True)
        self.actual = frame

    def nueva_consulta(self):
        for w in self.contenedor.winfo_children():
            w.destroy()
        self.actual = None
        self.estado = crear_estado_sistema()
        self.estado['preguntar'] = self.preguntar_gui   # enlaza el motor con la GUI
        self.cancelada = False

        dominios = []
        for meta in ONTOLOGIA.values():
            if meta.get('en_tamizaje_inicial') and meta['dominio'] not in dominios:
                dominios.append(meta['dominio'])
        self.paginas = []
        for i, dom in enumerate(dominios, start=1):
            claves = [k for k, m in ONTOLOGIA.items()
                      if m['dominio'] == dom and m.get('en_tamizaje_inicial')]
            self.paginas.append(PaginaSeccion(self.contenedor, self, dom, claves, i, len(dominios)))
        self.idx = -1
        self.mostrar(PaginaBienvenida(self.contenedor, self))

    def iniciar(self):
        self.ir_a(0)

    def ir_a(self, i):
        self.idx = i
        self.recalcular()
        self.paginas[i].mostrar_error('')
        self.mostrar(self.paginas[i])

    def recalcular(self):
        """Recorre las secciones en orden: actualiza visibilidad y devuelve las respuestas."""
        respuestas = {}
        for p in self.paginas:
            p.aplicar(respuestas)
        return respuestas

    def anterior(self):
        if self.idx > 0:
            self.ir_a(self.idx - 1)

    def siguiente(self):
        pagina = self.paginas[self.idx]
        respuestas = self.recalcular()
        error = pagina.validar(respuestas)
        if error:
            pagina.mostrar_error(error)
            return
        pagina.mostrar_error('')
        if self.idx + 1 < len(self.paginas):
            self.ir_a(self.idx + 1)
        else:
            self.finalizar(respuestas)

    # conexión con el motor 
    def finalizar(self, respuestas):
        # Registrar el tamizaje en la memoria de trabajo 
        for clave, meta in ONTOLOGIA.items():
            if not meta.get('en_tamizaje_inicial'):
                continue
            valor = respuestas.get(clave)
            if valor is None:
                registrar_hecho(self.estado, clave, meta['valor_por_defecto'], 'no_aplica')
            else:
                registrar_hecho(self.estado, clave, valor, 'usuario')
        # Forward y backward
        try:
            encadenamiento_adelante(self.estado)
            for objetivo in OBJETIVOS_BACKWARD:
                encadenamiento_atras(objetivo, self.estado)
        except ConsultaCancelada:
            self.destroy()
            return
        self.mostrar(PaginaResultados(self.contenedor, self))

    def preguntar_gui(self, clave, info):
        """Pregunta adicional que el motor pide en pleno razonamiento (backward)."""
        titulo = T.SECCIONES.get(info['dominio'], (info['dominio'], ''))[0]
        pagina = ttk.Frame(self.contenedor)
        centro = tk.Frame(pagina, bg=BG)
        centro.place(relx=0.5, rely=0.44, anchor='center')

        tk.Label(centro, text=f'UNA PREGUNTA MÁS · {titulo.upper()}', bg=BG, fg=MUTED,
                 font=fuente(9, True)).pack()
        tk.Label(centro, text=limpiar_pregunta(info['pregunta']), bg=BG, fg=TXT, font=fuente(17),
                 wraplength=WRAP, justify='center').pack(pady=(18, 10))
        tk.Label(centro, text='Según sus respuestas anteriores necesitamos este dato '
                              'para darle una orientación más precisa.',
                 bg=BG, fg=MUTED, font=fuente(10), wraplength=WRAP,
                 justify='center').pack(pady=(0, 26))
        entrada = Entrada(centro, clave, info)
        entrada.frame.pack()
        lbl_error = tk.Label(centro, text='', bg=BG, fg=ERROR, font=fuente(10))
        lbl_error.pack(pady=(14, 0))

        self._espera = tk.StringVar()

        def continuar():
            if entrada.leer() is None:
                lbl_error.config(text='Elija una respuesta para continuar.')
                return
            self._espera.set('ok')

        Boton(centro, 'Continuar', continuar, primario=True).pack(pady=(10, 0))
        self._entrada_actual, self._continuar_actual = entrada, continuar  # útil para pruebas

        self.mostrar(pagina)
        self.esperando = True
        self.wait_variable(self._espera)     # la ventana sigue activa mientras espera
        self.esperando = False
        if self.cancelada:
            raise ConsultaCancelada()
        valor = entrada.leer()
        self.actual = None
        pagina.destroy()
        return valor

    def cerrar(self):
        if self.esperando:
            self.cancelada = True
            self._espera.set('cancelada')    # desbloquea al motor luego se destruye la ventana
        else:
            self.destroy()

    # modo experto
    def abrir_modo_experto(self):
        win = tk.Toplevel(self)
        win.title('Explicación del razonamiento')
        win.geometry('780x520')
        win.configure(bg=BG)
        nb = ttk.Notebook(win)
        nb.pack(fill='both', expand=True, padx=16, pady=16)

        # Pestaña 1: memoria de trabajo
        f1 = ttk.Frame(nb, padding=12)
        nb.add(f1, text='Memoria de trabajo')
        ttk.Label(f1, text='Origen: usuario = respondido · R# = derivado por esa regla · '
                           'no_aplica = no se preguntó · no_cumplido = no se pudo demostrar',
                  style='Muted.TLabel', wraplength=700, justify='left').pack(anchor='w', pady=(0, 8))
        t1 = ttk.Treeview(f1, columns=('hecho', 'valor', 'origen'), show='headings')
        for col, ancho in (('hecho', 320), ('valor', 160), ('origen', 160)):
            t1.heading(col, text=col.capitalize())
            t1.column(col, width=ancho, anchor='w')
        for clave, info in self.estado['memoria_trabajo'].items():
            t1.insert('', 'end', values=(clave, info['valor'], info['regla_id'] or info['origen']))
        t1.pack(fill='both', expand=True)

        # Pestaña 2: reglas disparadas
        f2 = ttk.Frame(nb, padding=12)
        nb.add(f2, text='Reglas disparadas')
        t2 = ttk.Treeview(f2, columns=('orden', 'id', 'modo', 'nombre'), show='headings')
        for col, ancho in (('orden', 50), ('id', 60), ('modo', 80), ('nombre', 480)):
            t2.heading(col, text=col.capitalize())
            t2.column(col, width=ancho, anchor='w')
        for n, rid in enumerate(self.estado['reglas_disparadas'], start=1):
            r = REGLAS_POR_ID[rid]
            t2.insert('', 'end', values=(n, rid, r['modo'], r['nombre']))
        t2.pack(fill='both', expand=True)


def iniciar_gui():
    App().mainloop()