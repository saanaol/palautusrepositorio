from matchers import All, And, HasAtLeast, HasFewerThan, Or, PlaysIn


class QueryBuilder:
    def __init__(self, matcher=None):
        if matcher is None:
            self._matcher = All()
        else:
            self._matcher = matcher

    def plays_in(self, team):
        return QueryBuilder(
            And(self._matcher, PlaysIn(team))
        )

    def has_at_least(self, value, attribute):
        return QueryBuilder(
            And(self._matcher, HasAtLeast(value, attribute))
        )

    def has_fewer_than(self, value, attribute):
        return QueryBuilder(
            And(self._matcher, HasFewerThan(value, attribute))
        )

    def one_of(self, *queries):
        matchers = [query.build() for query in queries]

        return QueryBuilder(
            And(self._matcher, Or(*matchers))
        )

    def build(self):
        return self._matcher
