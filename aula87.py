class Computador:
    sistema_operacional = 'Windows 10'

    def __init__(self, marca, memoria_ram, placa_de_video):
        self.marca = marca
        self.memoria_ram = memoria_ram
        self.placa_de_video = placa_de_video

    def exibir_dados_do_computador(self):
        print(self.marca, self.memoria_ram, self.placa_de_video, self.sistema_operacional)

    @classmethod
    def computador_escritorio(cls, memoria_ram):
        return cls('Dell', memoria_ram, 'Placa de Vídeo - Baixo custo')
    
    @classmethod
    def computador_configuracao_pesado(cls, memoria_ram):
        return cls('Dell', memoria_ram, 'Placa de vídeo - Alto Nível')
    
    @staticmethod
    def roda_programas_pesadas(memoria_ram):
        if memoria_ram >= 8:
            return True
        else:
            return False
    
computador1 = Computador.computador_escritorio('8gb')  
computador2 =Computador.computador_configuracao_pesado('16gb')

print(computador1.memoria_ram)
print(computador2.memoria_ram)