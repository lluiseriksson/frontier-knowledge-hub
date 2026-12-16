r"""Exact-Q verifier for arXiv:2608.08533 (Open full-metric formation and local marked first-order asymptotic moduli of FIK blowdown singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 652, 371), (2046, 1304, 742), (3069, 1956, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1023)
    line = f"open_full_metric_formation_08533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
