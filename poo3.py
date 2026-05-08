class Computador:
    def __init__(self, marca, memoria_ram, placa_de_video):
        self.marca = marca
        self.memoria_ram = memoria_ram
        self.placa_de_video = placa_de_video

    def ligar(self):
        print('Estou ligando o computador.')

    def desligar(self):
        print('Estou desligando')
    
    def exibir_informacoes_do_computador(self):
        print(f'Computador da marca {self.marca} com {self.memoria_ram} de memoria ram e que usa placa de video {self.placa_de_video}')

computador1 = Computador('Asus', '8gb', 'Nvidia')

computador2 = Computador('LX', '15gb', 'iris')
print(computador1.marca)
print(computador1.memoria_ram)
print(computador1.placa_de_video)



   