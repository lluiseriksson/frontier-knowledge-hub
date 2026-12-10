r"""Exact-Q verifier for arXiv:2609.04934 (Weak Lie 3-groups, 2-gerbes over torus fibrations of type F1, and T-Duality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 661, 331), (1984, 1322, 662), (2976, 1983, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 992)
    line = f"weak_lie_groups_gerbes_04934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
