import random
from abc import ABC, abstractmethod

# ------------------ CLASSES BASE ------------------ #

class Hero(ABC):
    def __init__(self, name, level, ataque=0, defesa=0, hp=0):
        self.name = name
        self.level = level
        self.ataque = ataque
        self.defesa = defesa
        self.hp = hp + self.level * 10
        self.habilidade_ativa = False

    @abstractmethod
    def habilidade(self):
        pass

    def tentar_usar_habilidade(self):
        if not self.habilidade_ativa and random.random() < 0.3:
            self.habilidade()
            self.habilidade_ativa = True

    def resetar_habilidade(self):
        self.habilidade_ativa = False

    def __repr__(self):
        return f"{self.__class__.__name__}({self.name}, Lvl:{self.level}, HP:{self.hp})"


class Enemy(ABC):
    def __init__(self, name, level, ataque=0, defesa=0, hp=0):
        self.name = name
        self.level = level
        self.ataque = ataque
        self.defesa = defesa
        self.hp = hp
        self.habilidade_ativa = False

    @abstractmethod
    def habilidade(self):
        pass

    def tentar_usar_habilidade(self):
        if not self.habilidade_ativa and random.random() < 0.3:
            self.habilidade()
            self.habilidade_ativa = True

    def resetar_habilidade(self):
        self.habilidade_ativa = False

    def __repr__(self):
        return f"{self.__class__.__name__}({self.name}, Lvl:{self.level}, HP:{self.hp})"

# ------------------ HERÓIS ------------------ #

class Warrior(Hero):
    def __init__(self, name, level):
        super().__init__(name, level, ataque=10, defesa=8, hp=100)
    
    def habilidade(self):
        print(f"🗡️ O Guerreiro {self.name} usou Grito de Guerra! Defesa dobrada neste turno.")
        self.defesa *= 2

    def resetar_habilidade(self):
        if self.habilidade_ativa:
            self.defesa //= 2
            self.habilidade_ativa = False


class Archer(Hero):
    def __init__(self, name, level):
        super().__init__(name, level, ataque=8, defesa=5, hp=80)

    def habilidade(self):
        print(f"🏹 O Arqueiro {self.name} usou Mira Perfeita! Ataque aumentado neste turno.")
        self.ataque += 5

    def resetar_habilidade(self):
        if self.habilidade_ativa:
            self.ataque -= 5
            self.habilidade_ativa = False


class Mage(Hero):
    def __init__(self, name, level):
        super().__init__(name, level, ataque=12, defesa=4, hp=70)
        self.magic_damage = 15

    def habilidade(self):
        print(f"✨ O Mago {self.name} lançou Explosão Mágica! Ataque aumentado neste turno.")
        self.ataque += self.magic_damage

    def resetar_habilidade(self):
        if self.habilidade_ativa:
            self.ataque -= self.magic_damage
            self.habilidade_ativa = False

# ------------------ INIMIGOS ------------------ #

class Ogre(Enemy):
    def __init__(self, name, level):
        super().__init__(name, level, ataque=6, defesa=10, hp=120)

    def habilidade(self):
        print(f"💢 O Ogro {self.name} ficou furioso! Ataque e defesa aumentados neste turno.")
        self.ataque += 4
        self.defesa += 4

    def resetar_habilidade(self):
        if self.habilidade_ativa:
            self.ataque -= 4
            self.defesa -= 4
            self.habilidade_ativa = False


class Witch(Enemy):
    def __init__(self, name, level):
        super().__init__(name, level, ataque=10, defesa=6, hp=100)

    def habilidade(self):
        print(f"🔮 A Bruxa {self.name} conjurou magia poderosa! Ataque aumentado neste turno.")
        self.ataque += 5

    def resetar_habilidade(self):
        if self.habilidade_ativa:
            self.ataque -= 5
            self.habilidade_ativa = False


class Dragon(Enemy):
    def __init__(self, name, level):
        super().__init__(name, level, ataque=30, defesa=20, hp=250)

    def habilidade(self):
        print(f"🔥 O Dragão {self.name} entrou em fúria! Ataque aumentado neste turno.")
        self.ataque += 10

    def resetar_habilidade(self):
        if self.habilidade_ativa:
            self.ataque -= 10
            self.habilidade_ativa = False

# ------------------ DADOS ------------------ #

herois_dados = [
    ("Conan", 5, Warrior),
    ("Legolas", 4, Archer),
    ("Gandalf", 10, Mage),
    ("Esdras", 15, Warrior),
    ("Zeus", 22, Warrior),
    ("Zendai", 19, Archer),
    ("Dekan", 15, Mage),
    ("Brida", 17, Archer),
    ("Scar", 20, Warrior),
    ("Azzys", 17, Mage)
]

inimigos_dados = [
    ("Shrek", 6, Ogre),
    ("Morgana", 5, Witch),
    ("Smaug", 12, Dragon),
    ("Gambit", 20, Witch),
    ("Rudd", 16, Ogre),
    ("Balerion", 26, Dragon),
    ("Malt", 20, Ogre),
    ("Kaske", 12, Witch),
    ("Versaulg", 13, Dragon),
    ("Sillas", 22, Witch)
]

# Criar objetos
herois = [classe(name, level) for name, level, classe in herois_dados]
inimigos = [classe(name, level) for name, level, classe in inimigos_dados]

random.shuffle(herois)
random.shuffle(inimigos)

# ------------------ FUNÇÕES DE COMBATE ------------------ #

def calcular_dano(atacante, defensor):
    dano = atacante.ataque - (defensor.defesa * 0.5)
    if dano < 1:
        dano = 1
    defensor.hp -= dano
    print(f"{atacante.name} causa {dano:.1f} de dano em {defensor.name}! (HP restante: {defensor.hp:.1f})")


def combate_turno(heroi, inimigo):
    print(f"\n⚔️ {heroi.name} (HP {heroi.hp}) vs {inimigo.name} (HP {inimigo.hp}) ⚔️")

    while heroi.hp > 0 and inimigo.hp > 0:
        # Turno do herói
        heroi.tentar_usar_habilidade()
        calcular_dano(heroi, inimigo)
        heroi.resetar_habilidade()
        if inimigo.hp <= 0:
            print(f"💀 {inimigo.name} foi derrotado!")
            return "heroi"
        
        # Turno do inimigo
        inimigo.tentar_usar_habilidade()
        calcular_dano(inimigo, heroi)
        inimigo.resetar_habilidade()
        if heroi.hp <= 0:
            print(f"💀 {heroi.name} foi derrotado!")
            return "inimigo"

# ------------------ LOOP DE COMBATE ------------------ #

while herois and inimigos:
    heroi = herois[0]
    inimigo = inimigos[0]

    vencedor = combate_turno(heroi, inimigo)

    if vencedor == "heroi":
        inimigos.pop(0)
    else:
        herois.pop(0)

print("\n🏁 Fim da batalha!")
if herois:
    print("✅ Os heróis venceram!")
else:
    print("☠️ Os inimigos venceram!")
