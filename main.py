from kivy.app import App
from kivy.uix.label import Label

class PruebaApp(App):
    def build(self):
        return Label(text="FUNCIONA", font_size=60)

if __name__ == "__main__":
    PruebaApp().run()
