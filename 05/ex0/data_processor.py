from builtins import bool
from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    def __init__(self) -> None:
        super().__init__()
        self._count: int = 0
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
        if not self.validate(data):
            raise ValueError("Input value incompatible")

        if isinstance(data, list):
            for item in data:
                self._data.append((self._count, str(item)))
                self._count += 1
        else:
            self._data.append((self._count, str(data)))
            self._count += 1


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
        if not self.validate(data):
            raise ValueError("Input value incompatible")

        if isinstance(data, list):
            for item in data:
                self._data.append((self._count, item))
                self._count += 1
        else:
            self._data.append((self._count, data))
            self._count += 1


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            for k, v in data.items():  # type: ignore
                if not isinstance(k, str) or not isinstance(v, str):
                    print("false")
                    return False
            return True
        elif isinstance(data, list):
            for item in data:  # type: ignore
                if isinstance(item, dict):
                    for k, v in item.items():  # type: ignore
                        if not isinstance(k, str) or\
                           not isinstance(v, str):
                            return False
                else:
                    return False
            return True
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Input value incompatible")

        if isinstance(data, list):
            for element in data:
                out: list[str] = []
                for v in element.values():
                    out.append(v)
                self._data.append((self._count, f"{out[0]}: {out[1]}"))
                self._count += 1
        else:
            out_one: list[str] = []
            for v in data.values():
                out_one.append(v)
            self._data.append((self._count, f"{out_one[0]}: {out_one[1]}"))
            self._count += 1


def test_processor(proc: DataProcessor):
    num: int = 14
    flt: float = 3.14
    lst_num: list[int | float] = [12, 0, -3, 47.83]

    txt: str = "q"
    lst_str: list[str] = ["123", "qwe", "asd", "zxc", "wqefcwd"]

    dct: dict[str, str] = {"key1": "val1"}
    lst_dct: list[dict[str, str]] = [{"k0": "v0"}, {"k1": "v1"},
                                     {"k2": "v2"}, {"k3": "v3"},
                                     {"k4": "v4"}]
    bad_lst_dct: list[dict[Any, Any]] = [{"k0": "v0"}, {"k1": "v1"},
                                         {"k2": "v2"}, {"k3": "v3"},
                                         {5: True}]
    bad_lst_any: list[Any] = [{"k0": "v0"}, {"k1": "v1"},
                              {"k2": "v2"}, ("bk3", "bv3"),
                              {"k4": "v4"}]

    # Tests with validate
    if proc.validate(num):
        proc.ingest(num)
    if proc.validate(flt):
        proc.ingest(flt)
        print(proc.output())
    if proc.validate(lst_num):
        proc.ingest(lst_num)
        print(proc.output())
        print(proc.output())
        print(proc.output())
        print(proc.output())
        print(proc.output())

    if proc.validate(txt):
        proc.ingest(txt)
        print(proc.output())
    if proc.validate(lst_str):
        proc.ingest(lst_str)
        print(proc.output())
        print(proc.output())
        print(proc.output())
        print(proc.output())
        print(proc.output())

    if proc.validate(dct):
        proc.ingest(dct)
        print(proc.output())
    if proc.validate(lst_dct):
        proc.ingest(lst_dct)
        print(proc.output())
        print(proc.output())
        print(proc.output())
        print(proc.output())
        print(proc.output())
    if proc.validate(bad_lst_dct):
        proc.ingest(bad_lst_dct)
        print(proc.output())
        print(proc.output())
        print(proc.output())
        print(proc.output())
        print(proc.output())
    if proc.validate(bad_lst_any):
        proc.ingest(bad_lst_any)
        print(proc.output())
        print(proc.output())
        print(proc.output())
        print(proc.output())
        print(proc.output())

    # Tests without validate
    # proc.ingest(num)
    # proc.ingest(flt)
    # proc.ingest(lst_num)
    # proc.ingest(txt)
    # proc.ingest(lst_str)
    # proc.ingest(dct)
    # proc.ingest(lst_dct)


def main() -> None:
    print("Numeric Processor:")
    proc: DataProcessor = NumericProcessor()
    test_processor(proc)

    print("\nText Processsor:")
    proc = TextProcessor()
    test_processor(proc)

    print("\nLog Processsor:")
    proc = LogProcessor()
    test_processor(proc)


if __name__ == "__main__":
    main()
