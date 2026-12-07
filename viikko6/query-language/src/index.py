from statistics import Statistics
from player_reader import PlayerReader
from matchers import All, And, HasAtLeast, HasFewerThan, Not, PlaysIn

def main():
    url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
    reader = PlayerReader(url)
    stats = Statistics(reader)

    matcher_with_not = And(
        Not(HasAtLeast(2, "goals")),
        PlaysIn("NYR")
    )

    players_with_not = stats.matches(matcher_with_not)

    print("NYR players with fewer than two goals:")

    for player in players_with_not:
        print(player)

    matcher_with_fewer_than = And(
        HasFewerThan(2, "goals"),
        PlaysIn("NYR")
    )

    players_with_fewer_than = stats.matches(matcher_with_fewer_than)

    assert (
        [player.name for player in players_with_not]
        == [player.name for player in players_with_fewer_than]
    )

    print()
    print("Both queries returned the same players.")

    filtered_with_all = stats.matches(All())

    print()
    print("Number of all players:")
    print(len(filtered_with_all))

if __name__ == "__main__":
    main()
