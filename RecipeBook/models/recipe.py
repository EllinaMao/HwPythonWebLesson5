import uuid
from typing import List

from shared.timestamp import get_current_timestamp, get_readable_timestamp

class Recipe:
    def __init__(self, name: str, description: str, ingredients: List[str], instructions: str,
                 id: str = None, created_at: int = None):
        self.__id = id or str(uuid.uuid4())
        self.name = name
        self.description = description
        self.ingredients = ingredients
        self.instructions = instructions
        self.created_at = created_at or get_current_timestamp()

    def to_dict(self) -> dict:
        return {
            "id": self.__id,
            "name": self.name,
            "description": self.description,
            "ingredients": self.ingredients,
            "instructions": self.instructions,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Recipe":
        return cls(
            name=data["name"],
            description=data["description"],
            ingredients=data["ingredients"],
            instructions=data["instructions"],
            id=data.get("id"),
            created_at=data.get("created_at"),
        )

    def __str__(self):
        return (f"RecipeId: {self.__id}\nName: {self.name}\nDescription: {self.description}\n"
                f"Ingredients: {', '.join(self.ingredients)}\nInstructions: {self.instructions}\n"
                f"Created At: {get_readable_timestamp(self.created_at)}")

    @property
    def id(self):
        return self.__id

