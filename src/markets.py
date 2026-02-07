from collections import Counter
from src.client import run_query
from src.queries import GET_GLOBAL_STATS, GET_CONDITIONS


def get_protocol_stats():
    data = run_query(GET_GLOBAL_STATS)
    return data["globals"][0]


def get_oracle_leaderboard(limit=1000):
    data = run_query(GET_CONDITIONS, {"first": limit})
    conditions = data["conditions"]

    counter = Counter(c["oracle"] for c in conditions)
    return counter.most_common()
def get_oracle_concentration(limit=1000, top_n=3):
    data = run_query(GET_CONDITIONS, {"first": limit})
    conditions = data["conditions"]

    total = len(conditions)
    counter = Counter(c["oracle"] for c in conditions)
    top = counter.most_common(top_n)

    top_total = sum(count for _, count in top)
    concentration_pct = round((top_total / total) * 100, 2)

    return {
        "total_conditions": total,
        "top_oracles": top,
        "top_n_concentration_pct": concentration_pct,
    }
