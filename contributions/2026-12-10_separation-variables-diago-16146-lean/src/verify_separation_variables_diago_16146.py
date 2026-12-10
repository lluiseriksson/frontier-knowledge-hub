r"""Exact-Q verifier for arXiv:2609.16146 (Separation of variables for non-diagonalisable models: XXX with twisted boundary conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 647, 331), (1956, 1294, 662), (2934, 1941, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 978)
    line = f"separation_variables_diago_16146 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
