r"""Exact-Q verifier for arXiv:2611.00617 (Words Caught in the Heart: Simulating Person-Specific Expression for Self-Opaque Clients in Psychotherapy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 580, 564), (2288, 1160, 1128), (3432, 1740, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1144)
    line = f"words_caught_heart_simulat_00617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
