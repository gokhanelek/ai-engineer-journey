
from dataclasses import dataclass
import math


@dataclass
class Point:
    x: int
    y: int

    @classmethod
    def from_dict(cls, data) -> "Point":
        return cls(x=data["x"], y=data["y"])

    @property
    def is_diagonal(self) -> bool:
        return self.x == self.y

    def distance_to(self, other: "Point") -> float:
        return math.hypot(other.x - self.x, other.y - self.y)
