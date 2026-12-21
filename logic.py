from random import randint
import requests

class Pokemon:
    pokemons = {}

    def __init__(self, pokemon_trainer):
        self.pokemon_trainer = pokemon_trainer
        self.pokemon_number = randint(1, 1000)

        self._data = self._fetch_data()

        self.name = self._data.get("name", "Pikachu").capitalize()
        self.img = self._data.get("img", "https://githubusercontent.com")
        self.types = self._data.get("types", ["unknown"])
        self.hp = self._data.get("hp", 50)
        self.attack = self._data.get("attack", 50)
        self.defense = self._data.get("defense", 50)
        self.speed = self._data.get("speed", 50)
        self.base_experience = self._data.get("base_experience", 60)

        Pokemon.pokemons[pokemon_trainer] = self

    @staticmethod
    def _fetch_data_from_api(pokemon_id: int):
        url = f"https://pokeapi.co{pokemon_id}"
        response = requests.get(url, timeout=5)
        if response.status_code != 200:
            return None
        data = response.json()

        types = [t["type"]["name"] for t in data.get("types", [])]
        stats = {s["stat"]["name"]: s["base_stat"] for s in data.get("stats", [])}
        img_url = (
            data.get("sprites", {})
            .get("other", {})
            .get("home", {})
            .get("front_default")
        )
        return {
            "name": data.get("name", "unknown"),
            "img": img_url or "https://githubusercontent.com",
            "types": types or ["unknown"],
            "hp": stats.get("hp", 50),
            "attack": stats.get("attack", 50),
            "defense": stats.get("defense", 50),
            "speed": stats.get("speed", 50),
            "base_experience": data.get("base_experience", 60),
        }

    def _fetch_data(self):
        data = self._fetch_data_from_api(self.pokemon_number)
        if data is None:
            return {
                "name": "Pikachu",
                "img": "https://githubusercontent.com",
                "types": ["electric"],
                "hp": 35,
                "attack": 55,
                "defense": 40,
                "speed": 90,
                "base_experience": 112,
            }
        return data


    def get_name(self):
        return self.name

    def get_img(self):
        return self.img

    def get_types(self):
        return self.types

    def get_stats(self):
        return {
            "hp": self.hp,
            "attack": self.attack,
            "defense": self.defense,
            "speed": self.speed,
        }

    def get_base_experience(self):
        return self.base_experience


    def set_name(self, new_name: str):
        if not new_name or not isinstance(new_name, str):
            raise ValueError("Имя покемона должно быть непустой строкой.")
        self.name = new_name

    def train(self):
        self.hp += 10
        self.attack += 5
        self.defense += 3
        self.speed += 3
        return (
            f"{self.name} потренировался! Новые характеристики:\n"
            f"HP: {self.hp}, Атака: {self.attack}, Защита: {self.defense}, Скорость: {self.speed}"
        )

    def info(self):
        types_str = ", ".join(self.types)
        stats_str = (
            f"HP: {self.hp}, Атака: {self.attack}, Защита: {self.defense}, "
            f"Скорость: {self.speed}"
        )
        return (
            f"Имя твоего покемона: {self.name}\n"
            f"Типы: {types_str}\n"
            f"Характеристики: {stats_str}\n"
            f"Базовый опыт: {self.base_experience}"
        )

    def show_img(self):
        return self.img
