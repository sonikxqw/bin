__version__ = '0.0.1'

from kivy.app import App
from kivy.uix.button import Button


class MyApp(App):
    def build(self):
        return Button(text='Hello World')


if __name__ == '__main__':
    MyApp().run()
