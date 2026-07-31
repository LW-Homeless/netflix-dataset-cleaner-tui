from textual.widgets import Label

class CustomLabel(Label):
    DEFAULT_CSS = """
        Label {
            color: $success;
            text-style: bold;
            text-align: justify;
            width: 98%;
            margin: 1;
        }
    """


    def __init__(self, text, **kwargs):
        super().__init__(**kwargs)

        self.text = str(text)

    def compose(self):
        yield Label(self.text)
