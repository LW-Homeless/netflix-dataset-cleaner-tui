from textual.widgets import DataTable


class CustomDataTable(DataTable):
    DEFAULT_CSS = """
            CustomDataTable {
                height: 1fr;
                border: round rgb(120, 120, 120);
                scrollbar-background: rgb(120, 120, 120);
                scrollbar-gutter: stable;
                scrollbar-color: rgb(252, 192, 0);
                scrollbar-color-hover: rgb(255, 221, 97);
                scrollbar-background-hover: rgb(120, 120, 120);
                scrollbar-background-active: rgb(120, 120, 120);
                scrollbar-color-active: rgb(252, 192, 0);
            }

            CustomDataTable > .datatable--header {
               color: rgb(252, 192, 0);
            }
            """

    def __init__(self, columns, rows, **kwargs):
        super().__init__(**kwargs)

        self.__columns = columns
        self.__rows = rows

    def on_mount(self):
        self.update_custom_datatable()

    def update_custom_datatable(self):
        self.clear(columns=True)
        #self.add_columns(*self.__columns)
        self.add_columns(*[str(c) for c in self.__columns])
        for row in self.__rows:
            self.add_row(*[str(r) for r in row])

    def set_columns(self, columns):
        self.__columns = columns

    def set_rows(self, rows):
        self.__rows = rows
