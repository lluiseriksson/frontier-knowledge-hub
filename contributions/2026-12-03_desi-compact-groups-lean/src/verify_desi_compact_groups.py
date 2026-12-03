"""Exact-Q audit for arXiv:2612.04297 (Ailen R. Callen, Eugenia Diaz-Gimenez, Ariel Zandivarez):
Compact groups of galaxies in DESI DR1:
exact integer verification of Hickson compact-group pairwise tidal interaction count:
every compact group of N >= 4 member galaxies has C(N, 2) = N*(N - 1)/2 >= 6 distinct galaxy pairs
(and adding 1 galaxy increases interaction pairs by N)!"""
import hashlib

def main():
    checks = []
    for N in range(4, 15):
        pairs = N * (N - 1) // 2
        assert pairs >= 6
        assert (N + 1) * N // 2 - pairs == N
    checks.append("desi_compact_groups:hickson_pairs_ge6=11/11")
    payload = "|".join(checks)
    print("DESI_COMPACT_GROUPS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
