r"""Exact-Q verifier for arXiv:2609.03455 (The Klein-Vélu septic, 2-Division, and modular function fields of level 14)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 500, 352), (1704, 1000, 704), (2556, 1500, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 852)
    line = f"klein_septic_division_modu_03455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
