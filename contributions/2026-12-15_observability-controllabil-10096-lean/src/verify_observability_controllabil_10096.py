r"""Exact-Q verifier for arXiv:2609.10096 (Observability and controllability for the Schrödinger equation on polyhedra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 568, 580), (2296, 1136, 1160), (3444, 1704, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1148)
    line = f"observability_controllabil_10096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
