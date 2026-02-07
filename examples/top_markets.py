from src.markets import get_protocol_stats, get_oracle_leaderboard

# =========================
# Protocol stats
# =========================

print("\n=== Polymarket Protocol Stats ===\n")

stats = get_protocol_stats()
print(stats)


# =========================
# Oracle leaderboard
# =========================

print("\n=== Oracle Leaderboard ===\n")

leaderboard = get_oracle_leaderboard(1000)

for oracle, count in leaderboard[:10]:
    print(f"Oracle: {oracle}")
    print(f"Conditions created: {count}")
    print("-" * 40)
from src.markets import get_oracle_concentration

# =========================
# Oracle concentration
# =========================

print("\n=== Oracle Concentration ===\n")

concentration = get_oracle_concentration(1000, top_n=3)

print(f"Total conditions analyzed: {concentration['total_conditions']}")
print(f"Top 3 oracle concentration: {concentration['top_n_concentration_pct']}%\n")

for oracle, count in concentration["top_oracles"]:
    print(f"Oracle: {oracle} → {count} conditions")
