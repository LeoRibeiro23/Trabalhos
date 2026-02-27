class Time():
    def __init__(self,nome):
        self.nome = nome
        self.jogadores = 11

    def contratar(self):
        print("contratando um novo jogador")
        print(self.nome)

    def demitir(self):
        print("demitindo um jogador")
        print(self.nome)

    def treinar(self):
        print("treinando o time")
        print(self.nome)

time1 = Time("manchester united")
time2 = Time("manchester city")
time3 = Time("liverpool")

print(time1.contratar())
print(time2.demitir())
print(time3.treinar())
