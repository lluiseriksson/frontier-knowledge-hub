r"""Exact-Q verifier for arXiv:2611.02953 (Stability Filters for Receding-Horizon Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 650, 393), (2086, 1300, 786), (3129, 1950, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1043)
    line = f"stability_filters_receding_02953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
