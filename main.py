






































import os

from kivy.app import App
from kivy.core.window import Window
from kivy.utils import get_color_from_hex

from book.library import LibraryScreen

Window.clearcolor = get_color_from_hex("#090909")


class EmranApp(App):

    title = "EMRAN | روباه‌تر از روباه"

    def build(self):
        return LibraryScreen()


if __name__ == "__main__":
    EmranApp().run()
