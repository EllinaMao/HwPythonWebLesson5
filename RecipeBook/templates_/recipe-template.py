from abc import abstractmethod, ABC
from typing import List


class RecipeTemplate(ABC):
    @abstractmethod
    def render(self, recipes: List):
        pass

