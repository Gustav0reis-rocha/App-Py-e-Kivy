from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, FadeTransition, Screen
from kivy.lang import Builder
class TelaBoasVindas(Screen):
    pass
class TelaConteudo(Screen):
    pass
class BoasVindasScreenManager(ScreenManager):
    pass

class MeuApp(App):
    def build(self):
        self.title = "Meu App Kivy"
        return Builder.load_file("meuapp.kv")
    
if __name__ == "__main__":
    MeuApp().run()