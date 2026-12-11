import tkinter as tk
from tkinter import ttk, messagebox
import random
import statistics


class TorneoFutbol:

    def __init__(self, root):
        self.root = root
        self.root.title("Fixture de Fútbol y Estadística de Torneo")
        self.root.geometry("1020x620")
        self.root.minsize(1020, 620)

        self.equipos = []
        self.partidos = []
        self.ultimo_resultado = "Ninguno"

        self.crear_interfaz()

    # ==========================================
    # INTERFAZ PRINCIPAL
    # ==========================================

    def crear_interfaz(self):

        principal = ttk.Frame(self.root, padding=8)
        principal.pack(fill="both", expand=True)

        principal.columnconfigure(0, weight=1)
        principal.columnconfigure(1, weight=3)
        principal.rowconfigure(0, weight=1)

        # PANEL IZQUIERDO
        izquierda = ttk.LabelFrame(
            principal,
            text="Inscripción de Equipos",
            padding=10
        )
        izquierda.grid(
            row=0, column=0,
            sticky="nsew", padx=5, pady=5
        )

        izquierda.columnconfigure(0, weight=1)
        izquierda.rowconfigure(2, weight=1)

        ttk.Label(
            izquierda,
            text="Nombre del equipo:"
        ).grid(row=0, column=0, sticky="w")

        self.entrada_equipo = ttk.Entry(izquierda)
        self.entrada_equipo.grid(
            row=1, column=0,
            sticky="ew", pady=5
        )

        ttk.Button(
            izquierda,
            text="Agregar Equipo",
            command=self.agregar_equipo
        ).grid(row=2, column=0, sticky="ew", pady=3)

        ttk.Button(
            izquierda,
            text="Eliminar Equipo",
            command=self.eliminar_equipo
        ).grid(row=3, column=0, sticky="ew", pady=3)

        ttk.Button(
            izquierda,
            text="Cargar Ejemplo (6 Equipos)",
            command=self.cargar_ejemplo
        ).grid(row=4, column=0, sticky="ew", pady=3)

        ttk.Label(
            izquierda,
            text="Equipos inscritos:"
        ).grid(row=5, column=0, sticky="w", pady=(12, 3))

        self.lista_equipos = tk.Listbox(
            izquierda,
            height=12,
            font=("Arial", 10)
        )
        self.lista_equipos.grid(
            row=6, column=0,
            sticky="nsew", pady=5
        )

        izquierda.rowconfigure(6, weight=1)

        ttk.Button(
            izquierda,
            text="Generar Fixture",
            command=self.generar_fixture
        ).grid(row=7, column=0, sticky="ew", pady=8)

        # PANEL DERECHO
        derecha = ttk.Frame(principal)
        derecha.grid(
            row=0, column=1,
            sticky="nsew", padx=5, pady=5
        )

        derecha.columnconfigure(0, weight=1)
        derecha.rowconfigure(0, weight=2)
        derecha.rowconfigure(1, weight=3)

        # FIXTURE
        panel_fixture = ttk.LabelFrame(
            derecha,
            text="Fixture y Registro de Resultados",
            padding=8
        )
        panel_fixture.grid(
            row=0, column=0,
            sticky="nsew", pady=5
        )

        panel_fixture.columnconfigure(0, weight=1)
        panel_fixture.rowconfigure(0, weight=1)

        columnas = (
            "ID", "Jornada", "Local",
            "Visitante", "Marcador", "Estado"
        )

        self.tabla_partidos = ttk.Treeview(
            panel_fixture,
            columns=columnas,
            show="headings",
            height=7
        )

        anchos = [45, 70, 125, 125, 100, 90]

        for col, ancho in zip(columnas, anchos):
            self.tabla_partidos.heading(col, text=col)
            self.tabla_partidos.column(
                col, width=ancho,
                anchor="center"
            )

        self.tabla_partidos.grid(
            row=0, column=0,
            sticky="nsew"
        )

        scroll = ttk.Scrollbar(
            panel_fixture,
            orient="vertical",
            command=self.tabla_partidos.yview
        )
        scroll.grid(row=0, column=1, sticky="ns")

        self.tabla_partidos.configure(
            yscrollcommand=scroll.set
        )

        controles = ttk.Frame(panel_fixture)
        controles.grid(
            row=1, column=0,
            columnspan=2, pady=8
        )

        ttk.Label(
            controles,
            text="Goles local:"
        ).grid(row=0, column=0, padx=3)

        self.goles_local = ttk.Entry(controles, width=6)
        self.goles_local.grid(row=0, column=1, padx=3)

        ttk.Label(
            controles,
            text="Goles visitante:"
        ).grid(row=0, column=2, padx=3)

        self.goles_visitante = ttk.Entry(controles, width=6)
        self.goles_visitante.grid(row=0, column=3, padx=3)

        ttk.Button(
            controles,
            text="Guardar Resultado",
            command=self.guardar_resultado
        ).grid(row=0, column=4, padx=5)

        ttk.Button(
            controles,
            text="Simular Partido",
            command=self.simular_partido
        ).grid(row=0, column=5, padx=5)

        # PESTAÑAS INFERIORES
        panel_inferior = ttk.LabelFrame(
            derecha,
            text="Tabla de Posiciones y Estadísticas",
            padding=5
        )
        panel_inferior.grid(
            row=1, column=0,
            sticky="nsew", pady=5
        )

        panel_inferior.columnconfigure(0, weight=1)
        panel_inferior.rowconfigure(0, weight=1)

        self.pestanas = ttk.Notebook(panel_inferior)
        self.pestanas.grid(
            row=0, column=0,
            sticky="nsew"
        )

        # PESTAÑA POSICIONES
        tab_posiciones = ttk.Frame(self.pestanas)
        self.pestanas.add(
            tab_posiciones,
            text="Tabla de Posiciones"
        )

        columnas_pos = (
            "Pos", "Equipo", "PJ", "PG", "PE",
            "PP", "GF", "GC", "DG", "PTS",
            "Prom.GF", "Eficiencia"
        )

        self.tabla_posiciones = ttk.Treeview(
            tab_posiciones,
            columns=columnas_pos,
            show="headings"
        )

        for col in columnas_pos:
            self.tabla_posiciones.heading(
                col, text=col
            )
            self.tabla_posiciones.column(
                col, width=75, anchor="center"
            )

        self.tabla_posiciones.column(
            "Equipo", width=120
        )

        self.tabla_posiciones.pack(
            fill="both", expand=True
        )

        # PESTAÑA ESTADÍSTICAS
        tab_estadisticas = ttk.Frame(self.pestanas)

        self.pestanas.add(
            tab_estadisticas,
            text="Estadísticas del Torneo"
        )

        self.texto_estadisticas = tk.Text(
            tab_estadisticas,
            font=("Arial", 11),
            wrap="word",
            state="disabled"
        )
        self.texto_estadisticas.pack(
            fill="both", expand=True,
            padx=8, pady=8
        )

        # BARRA DE ESTADO
        self.estado = ttk.Label(
            self.root,
            text="Equipos: 0 | Partidos: 0/0 | Último resultado: Ninguno",
            relief="sunken",
            anchor="w",
            padding=5
        )
        self.estado.pack(
            side="bottom", fill="x"
        )

    # ==========================================
    # GESTIÓN DE EQUIPOS
    # ==========================================

    def agregar_equipo(self):

        nombre = self.entrada_equipo.get().strip()

        if not nombre:
            messagebox.showwarning(
                "Advertencia",
                "Ingrese el nombre del equipo."
            )
            return

        if any(
            nombre.casefold() == e.casefold()
            for e in self.equipos
        ):
            messagebox.showwarning(
                "Advertencia",
                "El equipo ya está registrado."
            )
            return

        if self.partidos:
            messagebox.showwarning(
                "Fixture existente",
                "No puede modificar los equipos después "
                "de generar el fixture."
            )
            return

        self.equipos.append(nombre)
        self.actualizar_lista()
        self.entrada_equipo.delete(0, tk.END)
        self.actualizar_estado()

    def eliminar_equipo(self):

        seleccion = self.lista_equipos.curselection()

        if not seleccion:
            messagebox.showwarning(
                "Advertencia",
                "Seleccione un equipo."
            )
            return

        if self.partidos:
            messagebox.showwarning(
                "Fixture existente",
                "No puede eliminar equipos después "
                "de generar el fixture."
            )
            return

        indice = seleccion[0]
        del self.equipos[indice]

        self.actualizar_lista()
        self.actualizar_estado()

    def actualizar_lista(self):

        self.lista_equipos.delete(0, tk.END)

        for equipo in self.equipos:
            self.lista_equipos.insert(
                tk.END, equipo
            )

    def cargar_ejemplo(self):

        if self.partidos:
            messagebox.showwarning(
                "Aviso",
                "Ya existe un fixture. No se puede cargar "
                "el ejemplo sin reiniciarlo."
            )
            return

        self.equipos = [
            "Barcelona",
            "Real Madrid",
            "Manchester City",
            "Bayern Munich",
            "Liverpool",
            "PSG"
        ]

        self.actualizar_lista()
        self.actualizar_estado()

    # ==========================================
    # GENERACIÓN DEL FIXTURE
    # ==========================================

    def generar_fixture(self):

        if len(self.equipos) < 2:
            messagebox.showwarning(
                "Advertencia",
                "Debe registrar al menos dos equipos."
            )
            return

        if self.partidos:
            respuesta = messagebox.askyesno(
                "Regenerar fixture",
                "Ya existe un fixture. "
                "¿Desea regenerarlo? Se perderán "
                "todos los marcadores."
            )

            if not respuesta:
                return

        self.partidos = []
        equipos = self.equipos.copy()

        # Método round robin
        if len(equipos) % 2 != 0:
            equipos.append(None)

        cantidad = len(equipos)
        jornadas = cantidad - 1
        mitad = cantidad // 2

        identificador = 1

        for jornada in range(jornadas):

            for i in range(mitad):

                local = equipos[i]
                visitante = equipos[cantidad - 1 - i]

                if local is not None and visitante is not None:

                    if jornada % 2 == 0:
                        local, visitante = visitante, local

                    self.partidos.append({
                        "id": identificador,
                        "jornada": jornada + 1,
                        "local": local,
                        "visitante": visitante,
                        "gl": None,
                        "gv": None,
                        "jugado": False
                    })

                    identificador += 1

            # Rotación de equipos
            equipos = (
                [equipos[0]] +
                [equipos[-1]] +
                equipos[1:-1]
            )

        self.actualizar_todo()

        messagebox.showinfo(
            "Fixture generado",
            f"Se generaron {len(self.partidos)} partidos."
        )

    # ==========================================
    # REGISTRO DE RESULTADOS
    # ==========================================

    def partido_seleccionado(self):

        seleccion = self.tabla_partidos.selection()

        if not seleccion:
            messagebox.showwarning(
                "Advertencia",
                "Seleccione un partido."
            )
            return None

        indice = self.tabla_partidos.index(
            seleccion[0]
        )

        return self.partidos[indice]

    def guardar_resultado(self):

        partido = self.partido_seleccionado()

        if partido is None:
            return

        try:
            gl = int(self.goles_local.get())
            gv = int(self.goles_visitante.get())

            if gl < 0 or gv < 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Error",
                "Los goles deben ser números enteros "
                "mayores o iguales a cero."
            )
            return

        partido["gl"] = gl
        partido["gv"] = gv
        partido["jugado"] = True

        self.ultimo_resultado = (
            f'{partido["local"]} {gl} - {gv} '
            f'{partido["visitante"]}'
        )

        self.limpiar_entradas()
        self.actualizar_todo()

    def simular_partido(self):

        partido = self.partido_seleccionado()

        if partido is None:
            return

        # Simulación de goles con probabilidades ponderadas
        goles_posibles = [0, 1, 2, 3, 4, 5, 6]
        probabilidades = [
            0.16, 0.27, 0.26, 0.17,
            0.09, 0.04, 0.01
        ]

        gl = random.choices(
            goles_posibles,
            weights=probabilidades
        )[0]

        gv = random.choices(
            goles_posibles,
            weights=probabilidades
        )[0]

        partido["gl"] = gl
        partido["gv"] = gv
        partido["jugado"] = True

        self.ultimo_resultado = (
            f'{partido["local"]} {gl} - {gv} '
            f'{partido["visitante"]}'
        )

        self.limpiar_entradas()
        self.actualizar_todo()

    def limpiar_entradas(self):

        self.goles_local.delete(0, tk.END)
        self.goles_visitante.delete(0, tk.END)

    # ==========================================
    # CÁLCULO DE ESTADÍSTICAS POR EQUIPO
    # ==========================================

    def calcular_estadisticas(self):

        datos = {}

        for equipo in self.equipos:

            datos[equipo] = {
                "PJ": 0,
                "PG": 0,
                "PE": 0,
                "PP": 0,
                "GF": 0,
                "GC": 0,
                "DG": 0,
                "PTS": 0
            }

        for partido in self.partidos:

            if not partido["jugado"]:
                continue

            local = partido["local"]
            visitante = partido["visitante"]

            gl = partido["gl"]
            gv = partido["gv"]

            datos[local]["PJ"] += 1
            datos[visitante]["PJ"] += 1

            datos[local]["GF"] += gl
            datos[local]["GC"] += gv

            datos[visitante]["GF"] += gv
            datos[visitante]["GC"] += gl

            if gl > gv:

                datos[local]["PG"] += 1
                datos[local]["PTS"] += 3

                datos[visitante]["PP"] += 1

            elif gl < gv:

                datos[visitante]["PG"] += 1
                datos[visitante]["PTS"] += 3

                datos[local]["PP"] += 1

            else:

                datos[local]["PE"] += 1
                datos[visitante]["PE"] += 1

                datos[local]["PTS"] += 1
                datos[visitante]["PTS"] += 1

        for equipo in datos:

            d = datos[equipo]

            d["DG"] = d["GF"] - d["GC"]

            pj = d["PJ"]

            d["PROM"] = (
                d["GF"] / pj if pj > 0 else 0
            )

            d["EF"] = (
                d["PTS"] / (3 * pj) * 100
                if pj > 0 else 0
            )

            d["PROMGC"] = (
                d["GC"] / pj if pj > 0 else 0
            )

        return datos

    # ==========================================
    # TABLA DE POSICIONES
    # ==========================================

    def actualizar_posiciones(self):

        for fila in self.tabla_posiciones.get_children():
            self.tabla_posiciones.delete(fila)

        datos = self.calcular_estadisticas()

        ordenados = sorted(
            datos.items(),
            key=lambda x: (
                -x[1]["PTS"],
                -x[1]["DG"],
                -x[1]["GF"],
                x[0].casefold()
            )
        )

        for posicion, (equipo, d) in enumerate(
            ordenados, start=1
        ):

            self.tabla_posiciones.insert(
                "",
                tk.END,
                values=(
                    posicion,
                    equipo,
                    d["PJ"],
                    d["PG"],
                    d["PE"],
                    d["PP"],
                    d["GF"],
                    d["GC"],
                    d["DG"],
                    d["PTS"],
                    f'{d["PROM"]:.2f}',
                    f'{d["EF"]:.1f}%'
                )
            )

    # ==========================================
    # ESTADÍSTICAS GENERALES DEL TORNEO
    # ==========================================

    def actualizar_estadisticas(self):

        jugados = [
            p for p in self.partidos
            if p["jugado"]
        ]

        pendientes = [
            p for p in self.partidos
            if not p["jugado"]
        ]

        total_partidos = len(self.partidos)
        partidos_jugados = len(jugados)
        partidos_pendientes = len(pendientes)

        total_goles = sum(
            p["gl"] + p["gv"] for p in jugados
        )

        promedio = (
            total_goles / partidos_jugados
            if partidos_jugados > 0 else 0
        )

        goles_partido = [
            p["gl"] + p["gv"] for p in jugados
        ]

        if len(goles_partido) >= 2:
            desviacion = statistics.stdev(
                goles_partido
            )
            desviacion_texto = f"{desviacion:.2f}"
        else:
            desviacion_texto = "N/A"

        datos = self.calcular_estadisticas()

        mas_goleador = "-"
        mejor_ataque = 0

        menos_vencido = "-"
        mejor_defensa = float("inf")

        for equipo, d in datos.items():

            if d["GF"] > mejor_ataque:
                mejor_ataque = d["GF"]
                mas_goleador = equipo

            if (
                d["PJ"] >= 1
                and d["PROMGC"] < mejor_defensa
            ):
                mejor_defensa = d["PROMGC"]
                menos_vencido = equipo

        if mejor_defensa == float("inf"):
            menos_vencido = "N/A"

        contenido = f"""
ESTADÍSTICAS GENERALES DEL TORNEO

Cantidad de equipos: {len(self.equipos)}

PARTIDOS
----------------------------------
Total de partidos: {total_partidos}
Partidos disputados: {partidos_jugados}
Partidos pendientes: {partidos_pendientes}

GOLES
----------------------------------
Total de goles anotados: {total_goles}
Promedio de goles por partido: {promedio:.2f}
Desviación estándar muestral: {desviacion_texto}

RENDIMIENTO
----------------------------------
Equipo más goleador: {mas_goleador}
Goles anotados: {mejor_ataque}

Valla menos vencida: {menos_vencido}
"""

        self.texto_estadisticas.config(
            state="normal"
        )

        self.texto_estadisticas.delete(
            "1.0", tk.END
        )

        self.texto_estadisticas.insert(
            tk.END, contenido
        )

        self.texto_estadisticas.config(
            state="disabled"
        )

    # ==========================================
    # ACTUALIZACIÓN DE TABLAS
    # ==========================================

    def actualizar_fixture(self):

        for fila in self.tabla_partidos.get_children():
            self.tabla_partidos.delete(fila)

        for p in self.partidos:

            if p["jugado"]:
                marcador = f'{p["gl"]} - {p["gv"]}'
                estado = "Jugado"
            else:
                marcador = "Pendiente"
                estado = "Pendiente"

            self.tabla_partidos.insert(
                "",
                tk.END,
                values=(
                    p["id"],
                    p["jornada"],
                    p["local"],
                    p["visitante"],
                    marcador,
                    estado
                )
            )

    def actualizar_estado(self):

        jugados = sum(
            1 for p in self.partidos
            if p["jugado"]
        )

        total = len(self.partidos)

        self.estado.config(
            text=(
                f"Equipos: {len(self.equipos)} | "
                f"Partidos: {jugados}/{total} | "
                f"Último resultado: {self.ultimo_resultado}"
            )
        )

    def actualizar_todo(self):

        self.actualizar_fixture()
        self.actualizar_posiciones()
        self.actualizar_estadisticas()
        self.actualizar_estado()


# ==========================================
# EJECUCIÓN DEL PROGRAMA
# ==========================================

if __name__ == "__main__":

    ventana = tk.Tk()

    aplicacion = TorneoFutbol(ventana)

    ventana.mainloop()