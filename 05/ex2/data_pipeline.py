from builtins import bool
from typing import Any, Protocol
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    def __init__(self) -> None:
        super().__init__()
        self._count: int = 0
        self._id: int = 0
        self._data: list[tuple[int, str]] = []

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def get_count(self):
        return self._count

    def output(self) -> tuple[int, str]:
        self._count -= 1
        return self._data.pop()


class ExportPlugin(Protocol):
    def __init__(self) -> None:
        super().__init__()

    def process_output(self, data: list[tuple[int, str]]) -> None:
        pass


class CSV_Plugin(ExportPlugin):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        output: str = str()
        i: int = 0
        for i in range(len(data)):
            if i == 0:
                output = "".join([output, data[i][1]])
            else:
                output = ",".join([output, data[i][1]])
        print(f"{self.__class__.__name__} Output:")
        print(output)


class JSON_Plugin(ExportPlugin):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        output: str = "{"
        i: int = 0
        for i in range(len(data)):
            if i == 0:
                output = f"{output}\"{data[i][0]}\": \"{data[i][1]}\""
            else:
                output = f"{output}, \"{data[i][0]}\": \"{data[i][1]}\""
        output = "".join([output, "}"])
        print(f"{self.__class__.__name__} Output:")
        print(output)


class DataStream():
    def __init__(self) -> None:
        self._data_proc: list[dict[DataProcessor, int]] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._data_proc.append({proc: 0})

    def process_stream(self, stream: list[Any]) -> None:
        if not self._data_proc:
            print("No processor found, no data")
            return
        for item in stream:
            err: bool = True
            for proc_info in self._data_proc:
                for proc in proc_info.keys():
                    if proc.validate(item):
                        err = False
                        proc.ingest(item)
                        if isinstance(item, list):
                            proc_info[proc] += item.__len__()
                        else:
                            proc_info[proc] += 1
                        continue
            if err:
                print(f"Can't process element in stream: {item}")

    def print_processors_stats(self) -> None:
        for proc in self._data_proc:
            for k, v in proc.items():
                print(f"{k.__class__.__name__}:  total {v} items processed, \
remaining {k.get_count()} on processor")

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proc_info in self._data_proc:
            for proc in proc_info.keys():
                lst: list[tuple[int, str]] = []
                i = 0
                while i < nb:
                    lst.insert(0, proc.output())
                    i += 1
                plugin.process_output(lst)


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
                self._data.append((self._id, str(item)))
                self._count += 1
                self._id += 1
        else:
            self._data.append((self._id, str(data)))
            self._count += 1
            self._id += 1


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
                self._data.append((self._id, item))
                self._count += 1
                self._id += 1
        else:
            self._data.append((self._id, data))
            self._count += 1
            self._id += 1


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            for k, v in data.items():  # type: ignore
                if not isinstance(k, str) or not isinstance(v, str):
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
                self._data.append((self._id, f"{out[0]}: {out[1]}"))
                self._count += 1
                self._id += 1
        else:
            out_one: list[str] = []
            for v in data.values():
                out_one.append(v)
            self._data.append((self._id, f"{out_one[0]}: {out_one[1]}"))
            self._count += 1
            self._id += 1


def main() -> None:
    print("== DataStream statistics ==\n")
    lst: list[Any] = [
        'Hello world',
        [3.14, -1, 2.71],
        [
            {'log_level': 'WARNING',
             'log_message': 'Telnet access! Use ssh instead'},
            {'log_level': 'INFO',
             'log_message': 'User wil is connected'}
        ],
        42,
        ['Hi', 'five']
    ]

    stream = DataStream()
    procs: list[DataProcessor] = [
        NumericProcessor(),
        TextProcessor(),
        LogProcessor()
    ]
    for proc in procs:
        print(f"Registering {proc.__class__.__name__}")
        stream.register_processor(proc)
    stream.process_stream(lst)
    stream.process_stream(lst)
    stream.process_stream(lst)
    stream.process_stream(lst)
    stream.process_stream(lst)
    print()
    stream.print_processors_stats()
    print()
    plugins: list[ExportPlugin] = [
        CSV_Plugin(),
        JSON_Plugin()
    ]
    for plugin in plugins:
        stream.output_pipeline(5, plugin)
        print()
    stream.print_processors_stats()


if __name__ == "__main__":
    print("=== Code Nexus - Data Pipeline ===\n")
    main()
