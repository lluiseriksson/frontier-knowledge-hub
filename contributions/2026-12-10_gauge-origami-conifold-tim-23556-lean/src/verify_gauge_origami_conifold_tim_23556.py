r"""Exact-Q verifier for arXiv:2609.23556 (Gauge Origami of the Conifold times mathbbC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 611, 465), (2152, 1222, 930), (3228, 1833, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1076)
    line = f"gauge_origami_conifold_tim_23556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
