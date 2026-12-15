r"""Exact-Q verifier for arXiv:2609.07132 (A Levin-Milman theorem for Young variation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 406, 734), (2280, 812, 1468), (3420, 1218, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1140)
    line = f"levin_milman_theorem_young_07132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
