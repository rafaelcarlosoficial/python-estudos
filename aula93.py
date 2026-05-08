from abc import ABC, abstractmethod

# class Camera(ABC):
#     @abstractmethod
#     def definir_tamanho_lente(self, tamanho):
#         pass

# class CameraProfissional(Camera):
#     def definir_tamanho_lente(self, tamanho):
#         print(f'Alterando a lente para {tamanho}')

# camera_profissional = CameraProfissional()
# camera_profissional.definir_tamanho_lente(5)


#desafio
class Monitor(ABC):
    @abstractmethod
    def aumentar_claridade(self, claridade):
        pass

    @abstractmethod
    def reduzir_claridade(self, claridade):
        pass

class MonitorFullHD(Monitor):
    def aumentar_claridade(self, claridade):
        print(f'A claridade foi aumentada para {claridade}')

    def reduzir_claridade(self, claridade):
        print(f'A claridade foi reduzida para {claridade}')

monitor_profissional = MonitorFullHD()
monitor_profissional.aumentar_claridade(5)
monitor_profissional.reduzir_claridade(6)