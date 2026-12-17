import sys as s


def display_analytics(scores: list):
    count = scores.__len__()
    if count == 0:
        print("No scores provided. \
Usage: python3 ft_score_analytics.py <score1> <score2> ...")
        return
    print("Scores processed: [", end="")
    total = 0
    highest = 0
    lowest = scores[0]
    for i in range(count):
        print(scores[i], end="")
        total += scores[i]
        if scores[i] > highest:
            highest = scores[i]
        if scores[i] < lowest:
            lowest = scores[i]
        if i != count - 1:
            print(", ", end="")
    print("]")
    print(f"Total players: {count}")
    print(f"Total score: {total}")
    print(f"Average score: {total / count}")
    print(f"High score: {highest}")
    print(f"Low score: {lowest}")
    print(f"Score range: {highest - lowest}")


def populate_list(argc: int, argv: list):
    i = 1
    lst = list()
    while i < argc:
        try:
            lst.append(int(argv[i]))
        except ValueError:
            print(f"Invalid parameter: '{argv[i]}'")
        finally:
            i += 1
    return lst


if __name__ == "__main__":
    argc = s.argv.__len__()
    print("=== Player Score Analytics ===")
    scores = populate_list(argc, s.argv)
    display_analytics(scores)
