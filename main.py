from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label

class NomeApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        # Título fixo no topo com cor lilás
        self.titulo = Label(
            text=' App de Boas-Vindas ',
            font_size=26,
            color=(0.3, 0.4, 0.8, 1),  # lilás
            size_hint=(1, 0.2),
            halign='center',
            valign='middle'
        )
        self.titulo.bind(size=self.titulo.setter('text_size'))

        # Campo de texto
        self.text_input = TextInput(
            hint_text='Digite seu nome',
            multiline=False,
            size_hint=(1, 0.2)
        )

        # Botão estilizado com cor
        self.button = Button(
            text='Enviar',
            background_color=(0.3, 0.4, 0.8, 1),  #
            color=(1, 1, 1, 1),  # texto branco
            font_size=18,
            size_hint=(1, 0.2),
            height=50
        )
        self.button.bind(on_press=self.exibir_mensagem)

        # Label centralizado
        self.label = Label(
            text='',
            font_size=18,
            halign='center',
            valign='middle',
            size_hint=(1, 0.4)
        )
        self.label.bind(size=self.label.setter('text_size'))

        # Adiciona os widgets ao layout
        self.layout.add_widget(self.titulo)
        self.layout.add_widget(self.text_input)
        self.layout.add_widget(self.button)
        self.layout.add_widget(self.label)

        return self.layout

    def exibir_mensagem(self, instance):
        nome = self.text_input.text.strip()
        if nome:
            self.label.text = f'Bem-vindo(a), {nome}!'
        else:
            self.label.text = 'Por favor, digite seu nome.'

if __name__ == '__main__':
    NomeApp().run()
