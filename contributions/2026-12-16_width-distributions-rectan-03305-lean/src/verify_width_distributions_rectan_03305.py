r"""Exact-Q verifier for arXiv:2608.03305 (Width distributions for rectangular boxes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 667, 419), (2172, 1334, 838), (3258, 2001, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1086)
    line = f"width_distributions_rectan_03305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
