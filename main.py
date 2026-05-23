from database.db import crear_tabla
from views.main_view import App

if __name__ == "__main__":
    crear_tabla()
    app = App()
    app.mainloop()