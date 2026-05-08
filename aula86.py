class Computador:
    sistema_operacional = 'Windows'
    def __init__(self, marca, memoria_ram, placa_de_video):
        self.marca = marca
        self.memoria_ram = memoria_ram
        self.placa_de_video = placa_de_video
    
    def ligar(self):
        print('Estou ligando o computador')

computador = Computador('ASUS', '8gb', 'NVIDIA')
print(computador)
computador.marca = 'ASUS'
print(computador.marca)
print(computador.sistema_operacional) 