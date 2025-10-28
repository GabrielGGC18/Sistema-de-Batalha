from abc import ABC, abstractmethod
import random
from collections import Counter


class Character(ABC):
    def __init__(self, name, level, hp, mana):
        self.name = name
        self.level = level
        self.hp = hp
        self.mana = mana

    @abstractmethod
    def stack(self):
        pass

    def base_power(self):
        return self.level * 10 + self.hp + self.mana

    def __str__(self):
        return f"{self.name} (Level {self.level}) - HP: {self.hp}, Mana: {self.mana}"

    @abstractmethod
    def power(self):
        pass


class Warrior(Character):
    def __init__(self, name, level, hp, mana, strength, bayblade):
        super().__init__(name, level, hp, mana)
        self.strength = strength
        self.bayblade = bayblade

    def stack(self):
        return "Java"

    def power(self):
        return self.base_power() + self.strength + self.bayblade * 5


class Archer(Character):
    def __init__(self, name, level, hp, mana, agility, invisibilidade):
        super().__init__(name, level, hp, mana)
        self.agility = agility
        self.invisibilidade = invisibilidade

    def stack(self):
        return "Python"

    def power(self):
        return self.base_power() + self.agility + self.invisibilidade * 4


class Wizard(Character):
    def __init__(self, name, level, hp, mana, intelligence, sword):
        super().__init__(name, level, hp, mana)
        self.intelligence = intelligence
        self.sword = sword

    def stack(self):
        return "C++"

    def power(self):
        return self.base_power() + self.intelligence + self.sword * 6


class Hero(Character):
    def __init__(self, name, level, hp, mana, faith, charisma):
        super().__init__(name, level, hp, mana)
        self.faith = faith
        self.charisma = charisma

    def stack(self):
        return "Go"

    def power(self):
        return self.base_power() + self.faith * 7 + self.charisma * 2


class Villain(Character):
    def __init__(self, name, level, hp, mana, hatred, curse):
        super().__init__(name, level, hp, mana)
        self.hatred = hatred
        self.curse = curse

    def stack(self):
        return "arroz"

    def power(self):
        return self.base_power() + self.hatred * 8 + self.curse * 3


def battle_simulator(char1, char2):
    """Retorna (winner, summary_string). winner é None em caso de empate."""
    power1 = char1.power()
    power2 = char2.power()

    summary = f"{char1.name} ({power1}) VS {char2.name} ({power2})\n"
    if power1 > power2:
        summary += f"🏆 {char1.name} venceu a batalha!"
        return char1, summary
    elif power2 > power1:
        summary += f"🏆 {char2.name} venceu a batalha!"
        return char2, summary
    else:
        summary += "⚔️ Empate!"
        return None, summary


def free_for_all_battle(characters):
    """Escolhe dois personagens distintos do conjunto e executa uma batalha."""
    if len(characters) < 2:
        return None, "Não há personagens suficientes para a batalha."
    c1, c2 = random.sample(characters, 2)
    return battle_simulator(c1, c2)


def hero_vs_villain_battle(heroes, villains):
    """Escolhe aleatoriamente um herói e um vilão e realiza a batalha."""
    if not heroes or not villains:
        return None, "Faltam heróis ou vilões para a batalha."
    h = random.choice(heroes)
    v = random.choice(villains)
    return battle_simulator(h, v)


def series_battles(mode, n, heroes, villains, all_characters):
    """Executa n batalhas no modo especificado e retorna estatísticas."""
    results = Counter()
    details = []
    for i in range(1, n + 1):
        if mode == "hv":
            winner, summary = hero_vs_villain_battle(heroes, villains)
        else:  # "ffa"
            winner, summary = free_for_all_battle(all_characters)
        details.append(f"Round {i}: {summary}")
        if winner is None:
            results["Empates"] += 1
        else:
            results[winner.name] += 1
    return results, details

s
warrior = Warrior("Thorfin", 10, 150, 30, 20, 3)
archer = Archer("Lyon", 8, 100, 50, 25, 2)
wizard = Wizard("Jhofrim", 12, 80, 120, 30, 4)
hero = Hero("Alexandre-O-Grande", 15, 130, 90, faith=20, charisma=10)
hero2 = Hero("Elenna", 9, 110, 60, faith=12, charisma=14)
villain = Villain("Morgrath", 14, 140, 80, hatred=25, curse=12)
villain2 = Villain("Zeroth", 11, 120, 70, hatred=18, curse=9)

heroes = [hero, hero2, warrior, archer]  
villains = [villain, villain2, wizard]     
characters = heroes + villains            


if __name__ == "__main__":
    print("⚔️ Simulador de Batalhas MALFATI (CLI)")
    print("Comandos: [1] HV (herói vs vilão em série)  [2] FFA (free-for-all)  [E] Sair")
    while True:
        cmd = input("Escolha modo (1/2) ou 'q' para sair: ").strip().lower()
        if cmd == "q":
            print("Saindo...")
            break
        if cmd not in ("1", "2"):
            print("Opção inválida.")
            continue

        try:
            n = int(input("Quantas batalhas executar? (padrão 5): ") or "5")
            if n <= 0:
                raise ValueError
        except ValueError:
            print("Número inválido, usando 5 batalhas.")
            n = 5

        mode = "hv" if cmd == "1" else "ffa"
        results, details = series_battles(mode, n, heroes, villains, characters)

        print("\nResultados detalhados:")
        for d in details:
            print(d)
        print("\nResumo de vitórias:")
       


        for name, cnt in results.most_common():
            print(f"{name}: {cnt}")
        print("-" * 40)
