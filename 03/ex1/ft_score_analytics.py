import sys as s


def display_analytics(scores: list[int]):
    count: int = len(scores)
    if count == 0:
        print("No scores provided. \
Usage: python3 ft_score_analytics.py <score1> <score2> ...")
        return
    print("Scores processed: [", end="")
    total: int = 0
    high: int = 0
    low: int = scores[0]
    for i in range(count):
        print(scores[i], end="")
        total += int(scores[i])
        if scores[i] > high:
            high = int(scores[i])
        if scores[i] < low:
            low = scores[i]
        if i != count - 1:
            print(", ", end="")
    print("]")
    print(f"Total players: {count}")
    print(f"Total score: {total}")
    print(f"Average score: {total / count}")
    print(f"High score: {high}")
    print(f"Low score: {low}")
    print(f"Score range: {high - low}")


def populate_list(argv: list[str]) -> list[int]:
    i: int = 1
    lst: list[int] = list()
    while i < len(argv):
        try:
            lst.append(int(argv[i]))
        except ValueError:
            print(f"Invalid parameter: '{argv[i]}'")
        finally:
            i += 1
    return lst


if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    scores = populate_list(s.argv)
    display_analytics(scores)
