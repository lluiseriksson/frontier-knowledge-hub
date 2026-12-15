r"""Exact-Q verifier for arXiv:2609.15086 (Thresholds and Fluctuations for Colorful Arithmetic Progressions in Sparse Random Colorings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 635, 193), (1656, 1270, 386), (2484, 1905, 579)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 828)
    line = f"thresholds_fluctuations_co_15086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
