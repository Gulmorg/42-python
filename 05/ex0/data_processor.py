from builtins import bool
from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    def __init__(self) -> None:
        super().__init__()
        self._count = 0
        self._data: list[tuple[int, str]] = []

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        self._count -= 1
        return self._data.pop()


class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, float) or isinstance(data, int):
            return True
        elif isinstance(data, list):
            for item in data:  # type: ignore
                if not isinstance(item, int) and not isinstance(item, float):
                    return False
            return True
        return False

    def ingest(self, data: int | float | list[int] | list[float]) -> None:
        if isinstance(data, int) or isinstance(data, float):
            self._data.append((self._count, str(data)))
            self._count += 1
        elif isinstance(data, list):  # type: ignore
            for item in data:
                if isinstance(item, int) or\
                   isinstance(item, float):  # type: ignore
                    self._data.append((self._count, str(item)))
                    self._count += 1
        else:
            raise ValueError("Input value incompatible")


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        elif isinstance(data, list):
            for item in data:  # type: ignore
                if not isinstance(item, str):
                    return False
            return True
        return False

    def ingest(self, data: str | list[str]) -> None:
        if isinstance(data, str):
            self._data.append((self._count, data))
            self._count += 1
        elif isinstance(data, list):  # type: ignore
            for item in data:
                if isinstance(item, str):  # type: ignore
                    self._data.append((self._count, item))
                    self._count += 1
        else:
            raise ValueError("Input value incompatible")


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool: #BLAME
        if isinstance(data, dict):
            for key in data:  # type: ignore
                if not isinstance(key, str) or not isinstance(data[key], str):
                    return False
        elif isinstance(data, list):
            for item in data:  # type: ignore
                if isinstance(item, dict):
                    for key in item:  # type: ignore
                        if not isinstance(key, str) or\
                           not isinstance(item[key], str):
                            return False
                return False
            return True
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if isinstance(data, dict):
            for key in data:  # type: ignore
                if isinstance(key, str) and isinstance(data[key], str):
                    self._data.append((self._count, str(data)))
                    self._count += 1

        elif isinstance(data, list):  # type: ignore
            for dct in data:
                for key in dct:  # type: ignore
                    if isinstance(key, str) and isinstance(dct[key], str):
                        self._data.append((self._count, str(dct)))
                        self._count += 1
        else:
            raise ValueError("Input value incompatible")


def main():
    txt = "q"
    num = 14
    flt = 3.14
    lst_num: list[int | float] = [12, 14.5, 11, 4, 0, -3, 47.83]
    lst_str: list[str] = ["123", "qwe", "asd", "zxc"]

    # Numeric Processor
    #print("Numeric Processor:")
    #proc = NumericProcessor()
    #if proc.validate(txt):
    #    proc.ingest(txt)  # type: ignore
    #    print(proc.output())
    #if proc.validate(num):
    #    proc.ingest(num)
    #    print(proc.output())
    #if proc.validate(flt):
    #    proc.ingest(flt)
    #    print(proc.output())
    #if proc.validate(lst_num):
    #    proc.ingest(lst_num)
    #    print(proc.output())
    #    print(proc.output())
    #    print(proc.output())
    #    print(proc.output())
    ## proc.ingest(txt)  # type: ignore

    ## TextProcessor
    #print("\nText Processsor:")
    #proc = TextProcessor()
    #if proc.validate(txt):
    #    proc.ingest(txt)
    #    print(proc.output())
    #if proc.validate(num):
    #    proc.ingest(num)  # type: ignore
    #    print(proc.output())
    #if proc.validate(flt):
    #    proc.ingest(flt)  # type: ignore
    #    print(proc.output())
    #if proc.validate(lst_str):
    #    proc.ingest(lst_str)
    #    print(proc.output())
    #    print(proc.output())
    #    print(proc.output())
    #    print(proc.output())
    ## proc.ingest(num)  # type: ignore

    dct = {"key1": "val1"}
    lst_dct = [{"k0": "v0"}, {"k1": "v1"},
               {"k2": "v2"}, {"k3": "v3"}, {"k4": "v4"}]

    # LogProcessor
    print("\nLog Processsor:")
    proc = LogProcessor()
    if proc.validate(txt):
        proc.ingest(txt)  # type: ignore
        print(proc.output())
    if proc.validate(num):
        proc.ingest(num)  # type: ignore
        print(proc.output())
    if proc.validate(flt):
        proc.ingest(flt)  # type: ignore
        print(proc.output())
    if proc.validate(lst_str):
        proc.ingest(lst_str)  # type: ignore
        print(proc.output())
        print(proc.output())
        print(proc.output())
        print(proc.output())
    if proc.validate(dct):
        proc.ingest(dct)  # type: ignore
        print(proc.output())
    if proc.validate(lst_dct):
        proc.ingest(lst_dct)
        print(proc.output())
        print(proc.output())
        print(proc.output())
        print(proc.output())
    if proc.validate(lst_num):
        proc.ingest(lst_num)  # type: ignore
        print(proc.output())
        print(proc.output())
        print(proc.output())
        print(proc.output())
    # proc.ingest(num)  # type: ignore


if __name__ == "__main__":
    main()
