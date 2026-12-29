from abc import abstractmethod
from typing import Protocol


class HealCapability(Protocol):
    def __init__(self) -> None:
        super().__init__()

    @abstractmethod
    def heal(self, target: str = "itself") -> str:
        raise NotImplementedError


class TransformCapability(Protocol):
    _transformed: bool = False

    def __init__(self) -> None:
        super().__init__()

    @abstractmethod
    def transform(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def revert(self) -> str:
        raise NotImplementedError
