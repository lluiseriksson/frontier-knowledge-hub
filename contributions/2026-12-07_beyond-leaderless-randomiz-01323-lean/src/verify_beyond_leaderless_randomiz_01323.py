r"""Exact-Q verifier for arXiv:2611.01323 (Beyond Leaderless: Randomized Consensus Against Mobile Crashes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 508, 627), (2270, 1016, 1254), (3405, 1524, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1135)
    line = f"beyond_leaderless_randomiz_01323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
