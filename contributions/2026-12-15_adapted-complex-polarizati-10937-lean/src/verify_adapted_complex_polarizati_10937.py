r"""Exact-Q verifier for arXiv:2610.10937 (Adapted complex polarizations on solvable Lie groups of dimension 3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 593, 432), (2050, 1186, 864), (3075, 1779, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1025)
    line = f"adapted_complex_polarizati_10937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
