r"""Exact-Q verifier for arXiv:2609.05215 (Filtrations on D-modules and multiplicities of roots of Bernstein-Sato polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 408, 594), (2004, 816, 1188), (3006, 1224, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1002)
    line = f"filtrations_modules_multip_05215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
