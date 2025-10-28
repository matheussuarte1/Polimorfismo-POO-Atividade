import random
from abc import ABC, abstractmethod

# ------------------ CLASSES BASE ------------------ #

class Hero(ABC):
    def __init__(self, name, level, ataque=0, defesa=0, hp = 0):
        self.name = name
        self.level = level
        self.ataque = ataque
        self.defesa = defesa
        self.hp = hp + self.level * 10

    @abstractmethod
    def habilidade(self):
        pass

    def __repr__(self):
        return f"{self.__class__.__name__}({self.name}, Lvl:{self.level}, HP:{self.hp})"


class Enemy(ABC):
    def __init__(self, name, level, ataque=0, defesa=0, hp=0):
        self.name = name
        self.level = level
        self.ataque = ataque
        self.defesa = defesa
        self.hp = hp
    @abstractmethod
    def habilidade(self):
        pass

    def __repr__(self):
        return f"{self.__class__.__name__}({self.name}, Lvl:{self.level}, HP:{self.hp})"


# ------------------ HERÓIS ------------------ #

class Warrior(Hero):
    def __init__(self, name, level, ataque=10, defesa=8, hp=100, esquiva=30, arma="Espada"):
        super().__init__(name, level, ataque, defesa, hp)
        self.esquiva = esquiva
        self.arma = arma
        self.habilidade_ativa = False
    
    def habilidade(self):
        print(f"🗡️ O Guerreiro {self.name} utilizou o Grito de Guerra! Defesa dobrada temporariamente.")
        self.defesa *= 2


class Archer(Hero):
    def __init__(self, name, level, ataque=8, defesa=5, hp=80, precisao=10, arma="Arco"):
        super().__init__(name, level, ataque, defesa, hp)
        self.precisao = precisao
        self.arma = arma
        self.habilidade_ativa = False

    def habilidade(self):
        print(f"🏹 O Arqueiro {self.name} usou Mira Perfeita! Ataque aumentado.")
        self.ataque += 5


class Mage(Hero):
    def __init__(self, name, level, ataque=12, defesa=4, hp=70, magic_damage=15, arma="Cajado"):
        super().__init__(name, level, ataque, defesa, hp)
        self.magic_damage = magic_damage
        self.arma = arma
        self.habilidade_ativa = False

    def habilidade(self):
        print(f"✨ O Mago {self.name} lançou uma explosão mágica! Ataque aumentado significativamente.")
        self.ataque += self.magic_damage


# ------------------ INIMIGOS ------------------ #

class Ogre(Enemy):
    def __init__(self, name, level, ataque=6, defesa=10, hp=120, arma="Clava"):
        super().__init__(name, level, ataque, defesa, hp)
        self.arma = arma
        self.habilidade_ativa = False

    def habilidade(self):
        print(f"💢 O Ogro {self.name} ficou furioso! Ataque aumentado.")
        self.ataque += 4
        self.defesa += 4


class Witch(Enemy):
    def __init__(self, name, level, ataque=10, defesa=6, hp=100, arma="Cajado"):
        super().__init__(name, level, ataque, defesa, hp)
        self.arma = arma
        self.habilidade_ativa = False

    def habilidade(self):
        print(f"🔮 A Bruxa {self.name} conjurou uma magia poderosa! Ataque aumentado.")
        self.ataque += 5


class Dragon(Enemy):
    def __init__(self, name, level, ataque=30, defesa=20, hp=250):
        super().__init__(name, level, ataque, defesa, hp)
        self.habilidade_ativa = False

    def habilidade(self):
        print(f"🔥 O Dragão {self.name} cuspiu fogo em fúria! Ataque aumentado muito!")
        self.ataque += 10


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

herois = [classe(name, level) for name, level, classe in herois_dados]
inimigos = [classe(name, level) for name, level, classe in inimigos_dados]

# Embaralhar
random.shuffle(herois)
random.shuffle(inimigos)

# ------------------ FUNÇÕES DE COMBATE ------------------ #

def calcular_dano(atacante, defensor):
    ataque_temp = atacante.ataque
    defesa_temp = defensor.defesa

    # Aplicar habilidades temporárias
    if hasattr(atacante, "habilidade_ativa") and atacante.habilidade_ativa:
        if isinstance(atacante, Warrior):
            defesa_temp *= 2
        elif isinstance(atacante, Archer):
            ataque_temp += 5
        elif isinstance(atacante, Mage):
            ataque_temp += atacante.magic_damage
        atacante.habilidade_ativa = False  # efeito só para este turno

    dano = ataque_temp - (defesa_temp * 0.5)
    if dano < 1:
        dano = 1
    defensor.hp -= dano
    print(f"{atacante.name} causa {dano:.1f} de dano em {defensor.name}! (HP restante: {defensor.hp:.1f})")


def tentar_usar_habilidade(personagem):
    chance = 0.3  # 30% de chance
    if random.random() < chance:
        personagem.habilidade()
        personagem.habilidade_ativa = True

def combate_turno(heroi, inimigo):
    print(f"\n⚔️ {heroi.name} (HP {heroi.hp}) vs {inimigo.name} (HP {inimigo.hp}) ⚔️")

    while heroi.hp > 0 and inimigo.hp > 0:
        # Turno do herói
        tentar_usar_habilidade(heroi)
        calcular_dano(heroi, inimigo)
        if inimigo.hp <= 0:
            print(f"💀 {inimigo.name} foi derrotado!")
            return "heroi"
        
        # Turno do inimigo
        tentar_usar_habilidade(inimigo)
        calcular_dano(inimigo, heroi)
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
