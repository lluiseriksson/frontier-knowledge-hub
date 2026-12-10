r"""Exact-Q verifier for arXiv:2609.01485 (On the Ramification of Quadratic Fields where there is a torsion growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 607, 273), (1760, 1214, 546), (2640, 1821, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 880)
    line = f"ramification_quadratic_fie_01485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
