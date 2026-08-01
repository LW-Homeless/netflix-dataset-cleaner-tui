from pathlib import Path
import asyncio

from textual.screen import Screen
from textual.widgets import Header, Footer
from textual.containers import Horizontal, Vertical

from src.app.widgets.custom_Info_panel import CustomInfoPanel
from src.app.widgets.custom_process_log import CustomProcessLog
from src.app.widgets.custom_data_table import CustomDataTable
from src.app.widgets.custom_label import CustomLabel

from src.core.clean_netflix_dataset import CleanNetflixDataset


class MainScreen(Screen):
    BINDINGS = [
        ("q", "quit", "Cerrar Aplicación"),
        ("t", "launch_process", "Ejecutar ETL")
    ]

    def __init__(self):
        super().__init__()

        self.title = "Clean Netflix Dataset"
        self.__data_set = Path(__file__).resolve().parents[3] /"data"/"netflix_titles.csv"

        self.__df = CleanNetflixDataset(self.__data_set)
        self.__df.load_dataset()

        self.__flag = False

    def compose(self):
        yield Header(show_clock=True)
        with Horizontal(id="main_layout"):
            yield CustomProcessLog(id="process-log")
            with Vertical(id="rigth-panel"):
                yield CustomInfoPanel("Tipos de Datos del Dataset", id = "panel-resumen")
                yield CustomInfoPanel("Valores Nulos del Dataset", id = "panel-null")
                yield CustomInfoPanel("Primeros 30 registros Dataset", id = "panel-head")
                yield CustomInfoPanel("ütimos 30 registros Dataset", id = "panel-tail")
        yield Footer()

    def on_mount(self):
        info_dataset_table = CustomDataTable(
            columns = list(self.__df.get_info_dataset().columns),
            rows = list(self.__df.get_info_dataset().itertuples(index=False)),
        )

        self.query_one("#panel-resumen", CustomInfoPanel).show_widget(info_dataset_table)

        null_values_dataset_table = CustomDataTable(
            columns = ["Columns", "Null Values"],
            rows = list(self.__df.get_null_value_dataset().itertuples()),
        )

        self.query_one("#panel-null", CustomInfoPanel).show_widget(null_values_dataset_table)

        head_dataset_table = CustomDataTable(
            columns = list(self.__df.get_head_values_dataframe().columns),
            rows = list(self.__df.get_head_values_dataframe().itertuples(index=False)),
        )

        self.query_one("#panel-head", CustomInfoPanel).show_widget(head_dataset_table)

        tail_dataset_table = CustomDataTable(
            columns = list(self.__df.get_tail_values_dataframe().columns),
            rows = list(self.__df.get_tail_values_dataframe().itertuples(index=False)),
        )

        self.query_one("#panel-tail", CustomInfoPanel).show_widget(tail_dataset_table)

    def update_all_custom_info_panel(self):
        # actualizo el panel-resumen
        panel_resumen = self.query_one("#panel-resumen", CustomInfoPanel)
        table = panel_resumen.query_one(CustomDataTable)
        table.set_columns(list(self.__df.get_info_dataset().columns))
        table.set_rows(list(self.__df.get_info_dataset().itertuples(index=False)))
        table.update_custom_datatable()
        panel_resumen.show_widget(table)

        # actualizo el panel-null
        panel_null = self.query_one("#panel-null", CustomInfoPanel)
        table = panel_null.query_one(CustomDataTable)
        table.set_columns(["Columns", "Null Values"])
        table.set_rows(list(self.__df.get_null_value_dataset().itertuples()))
        table.update_custom_datatable()
        panel_null.show_widget(table)

        # actualizo el panel-head
        panel_head = self.query_one("#panel-head", CustomInfoPanel)
        table = panel_head.query_one(CustomDataTable)
        table.set_columns(list(self.__df.get_head_values_dataframe().columns))
        table.set_rows(list(self.__df.get_head_values_dataframe().itertuples(index=False)))
        table.update_custom_datatable()
        panel_null.show_widget(table)

        # actualizo el panel-tail
        panel_tail = self.query_one("#panel-tail", CustomInfoPanel)
        table = panel_tail.query_one(CustomDataTable)
        table.set_columns(list(self.__df.get_tail_values_dataframe().columns))
        table.set_rows(list(self.__df.get_tail_values_dataframe().itertuples(index=False)))
        table.update_custom_datatable()
        panel_tail.show_widget(table)

    def update_custom_process_log(self, info):
        log = self.query_one("#process-log", CustomProcessLog)
        log.add_widget(CustomLabel(info))

    async def etl_process(self):
        # Analisis de dataframe
        self.notify("dentro de etl_process")
        self.update_custom_process_log("Iniciando análisis")

        self.update_custom_process_log("Requerimiento de análisis:\n"
                                       "1.- Eliminar columnas no necesarias para el analisis."
                                       "\n2.- Eliminar espacios en blancos (inicio - Fin) de las colunas de tipo de dato (str)."
                                       "\n3.- Convertir columna (date_added) a tipo de dato (datetime64)."
                                       "\n4.- Dividir los datos columna (duration) en duración, y categorizar min, season, seasons."
                                       "\n5.- Calcular el porcentaje de valores nulos."
                                       "\n6.- Eliminar valores nulos menores 0.10 %."
                                       "\n7.- Etiquetar valores nulos sin información con el valor 'sin información'.")
        self.update_custom_process_log("=" * 142)
        await asyncio.sleep(2)

        self.update_custom_process_log("\u2022 Eliminando columnas que no son necesarias para el análisis.")
        self.__df.removing_unnecessary_columns(columns=['cast', 'description'])
        self.update_custom_process_log("\u2022 Eliminando columnas cast, description.")
        self.update_all_custom_info_panel()
        self.update_custom_process_log("\u2022 Actualizando paneles de resumen.")
        self.update_custom_process_log("=" * 142)
        await asyncio.sleep(2)

        self.update_custom_process_log("\u2022 Eliminando espacios en blanco inicio - final de las columnas de tipo str.")
        self.__df.removing_blank_spaces()
        self.update_custom_process_log("=" * 142)
        await asyncio.sleep(2)

        self.update_custom_process_log("\u2022 Convirtiendo la columna date_added a tipo fecha.")
        self.__df.converting_date_format()
        self.update_custom_process_log("\u2022 Actualizando paneles de resumen.")
        self.update_all_custom_info_panel()
        self.update_custom_process_log("=" * 142)

        self.update_custom_process_log("\u2022 La columna duration contiene datos mixto, ej: 90 min, 1 Season, 2 Seasons.")
        self.update_custom_process_log("\u2022 Para facilitar análisis futuros, la columna duration se mantendrá"
                                       " los valores numérico y en una nueva columna llamada type_duration se almacenará"
                                       " el tipo los valores (min. season, seasons).")
        self.__df.split_columns()
        self.update_all_custom_info_panel()
        self.update_custom_process_log("=" * 142)

        self.update_custom_process_log("\u2022 Para los valores nulos de la columnas director, country"
                                       " los igualremos con la frase 'sin informacion'")
        self.__df.replacing_null_values_columns(columns=['director', 'country'], value="sin informacion")
        self.update_custom_process_log("\u2022 Actualizando paneles de resumen.")
        self.update_all_custom_info_panel()
        self.update_custom_process_log("=" * 142)

        self.update_custom_process_log("\u2022 Calculando porcentajes (%) de valores nulos.")
        self.update_custom_process_log(self.__df.percent_null_value_dataset())
        self.update_custom_process_log("=" * 142)
        await asyncio.sleep(2)

        self.update_custom_process_log("\u2022 Eliminando registros menores a 0.10 %")
        self.__df.removing_null_values_columns(columns=['date_added', 'rating', 'duration'])
        self.update_custom_process_log("\u2022 Actualizando paneles de resumen.")
        self.update_all_custom_info_panel()
        self.update_custom_process_log("=" * 142)

        self.update_custom_process_log("\u2022 Guardado archivo en el directorio data.")
        self.__df.save_file()

        self.update_custom_process_log("\u2022 Proceso finalizado.")

    async def action_launch_process(self):
        if self.__flag:
            self.__df.load_dataset()
            self.update_all_custom_info_panel()
            log = self.query_one("#process-log", CustomProcessLog)
            await log.remove_children()
        else:
            self.__flag = True

        await self.etl_process()













