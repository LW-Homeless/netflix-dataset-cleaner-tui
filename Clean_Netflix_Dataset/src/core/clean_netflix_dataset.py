from os import path

from pandas import read_csv
from pandas import DataFrame, to_datetime


class CleanNetflixDataset:
    """
    Encapsula el pipeline ETL para un dataset de Netflix(netflix_title.csv)

    a clase carga un archivo CSV en un DataFrame de pandas y expone métodos
    para inspeccionarlo (info general, valores nulos, muestras head/tail) y
    para transformarlo (limpieza de columnas, formato de fechas, división de
    la columna 'duration', manejo de valores nulos) hasta dejarlo listo para
    ser guardado como un nuevo archivo CSV.

    El DataFrame interno (`__df`) es un atributo privado: no se accede
    directamente desde fuera de la clase, solo a través de los métodos
    públicos definidos aquí.

    Attributes:
        __df (DataFrame | None): DataFrame con los datos cargados. Es None
            hasta que se llama a `load_dataset()`.
        __file_path (str): Ruta del archivo CSV de origen.
    """
    def __init__(self, file_path):
        """
        Inicializa la clase con la ruta del archivo a procesar.

        Args:
            file_path (str): Ruta al archivo CSV que se desea cargar y
                procesar. El dataset no se carga en este punto, solo se
                guarda la ruta.
        """
        self.__df = None
        self.__file_path = file_path

    def load_dataset(self):
        """
        Carga el archivo CSV indicado en `__file_path` hacia `__df`.

        Debe llamarse antes de usar cualquier otro método que dependa del
        DataFrame (info, nulos, head/tail, o los métodos del proceso ETL).
        """
        self.__df = read_csv(self.__file_path)

    def get_info_dataset(self):
        """
        Genera un resumen de las columnas del dataset.

        Returns:
            DataFrame: Tabla con tres columnas:
                - 'Columns': nombre de cada columna del dataset.
                - 'Dtype': tipo de dato de cada columna.
                - 'non-null Count': cantidad de valores no nulos por columna.
        """
        df_info = DataFrame({
            'Columns': self.__df.columns,
            'Dtype': self.__df.dtypes,
            'non-null Count': self.__df.count().values
        })

        return df_info

    def get_null_value_dataset(self):
        """
        Cuenta los valores nulos por columna.

        Returns:
            DataFrame: Una columna con la cantidad de valores nulos (NaN)
                por cada columna del dataset.
        """
        df = self.__df.isna().sum()
        df = df.to_frame()
        return df

    def get_head_values_dataframe(self):
        """
        Obtiene las primeras filas del dataset.

        Returns:
            DataFrame: Las primeras 30 filas de `__df`.
        """
        return self.__df.head(30)

    def get_tail_values_dataframe(self):
        """
        Obtiene las últimas filas del dataset.

        Returns:
            DataFrame: Las últimas 30 filas de `__df`.
        """
        return self.__df.tail(30)

    def percent_null_value_dataset(self):
        """
        Calcula el porcentaje de valores nulos por columna.

        Returns:
            str: Representación en texto (vía `Series.to_string()`) del
                porcentaje de valores nulos de cada columna, redondeado a
                2 decimales.
        """
        rows = self.__df.shape[0]
        percent_null = (self.__df.isnull().sum() / rows * 100).round(2)
        return percent_null.to_string()

    def removing_blank_spaces(self):
        """
        Elimina espacios en blanco al inicio/final de las columnas de texto.

        Recorre todas las columnas del dataset y, para aquellas cuyo dtype
        sea "str", aplica `str.strip()` sobre sus valores.

        Nota:
            La comparación `str(self.__df[col].dtype) == "str"` no coincide
            con el dtype típico de pandas para texto (que es "object"), por
            lo que en la práctica este método puede no limpiar ninguna
            columna. Revisar si se buscaba comparar contra "object".
        """
        for col in self.__df.columns:
            if str(self.__df[col].dtype) == "str":
                self.__df[col] = self.__df[col].str.strip()


    def removing_unnecessary_columns(self,columns):
        """
        Elimina columnas que no son necesarias para el análisis.

        Args:
            columns (list[str] | str): Nombre o lista de nombres de columnas
            a eliminar del dataset.
        """
        self.__df.drop(columns=columns, inplace=True)

    def converting_date_format(self):
        """
        Convierte la columna 'date_added' a tipo datetime.

        Sobrescribe la columna 'date_added' del dataset usando
        'pandas.to_datetime'.
        """
        self.__df['date_added'] = to_datetime(self.__df['date_added'])

    def removing_null_values_columns(self, columns):
        """
        Elimina las filas con valores nulos en columnas específicas.

        Args:
            columns (list[str] | str): Columna o columnas sobre las que se
            evaluarán los valores nulos.
        """
        self.__df.dropna(subset=columns, inplace=True)

    def replacing_null_values_columns(self, columns, value):
        """
        Reemplaza los valores nulos de una o más columnas por un valor fijo.

       Args:
           columns (list[str] | str): Columna o columnas a las que se les
               reemplazarán los valores nulos.
           value: Valor con el que se completarán los valores nulos.
       """
        self.__df[columns] = self.__df[columns].fillna(value)

    def split_columns(self):
        """
        Divide la columna 'duration' en valor numérico y tipo de duración.

        La columna original 'duration' (por ejemplo "90 min" o "2 Seasons")
        se separa en dos columnas:
            - 'duration': parte numérica, convertida a tipo entero (Int64).
            - 'type_duration': unidad de la duración (por ejemplo "min",
              "Season" o "Seasons").

        La nueva columna 'type_duration' se reubica en la posición de
        índice 9 del DataFrame.
        """
        self.__df[['duration', 'type_duration']] = self.__df['duration'].str.split(" ", n=1, expand=True)
        self.__df['duration'] = self.__df['duration'].astype('Int64')

        col = self.__df.pop('type_duration')
        self.__df.insert(9,'type_duration', col)

    def save_file(self):
        """
        Guarda el dataset procesado como 'data.csv'.

        El archivo se guarda en el mismo directorio que `__file_path`
        (el archivo de origen), sin incluir el índice del DataFrame.
        """
        dirname = path.dirname(self.__file_path)
        self.__df.to_csv(path.join(dirname, 'data.csv'), index=False)


