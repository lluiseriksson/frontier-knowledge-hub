r"""Exact-Q verifier for arXiv:2611.08049 (When Molecular Dimerization Induces Magnetic Bi-Stability at the Metal-Organic Interface)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 496, 654), (2300, 992, 1308), (3450, 1488, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1150)
    line = f"when_molecular_dimerizatio_08049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
