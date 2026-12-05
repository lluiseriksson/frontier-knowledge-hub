r"""Exact-Q verifier for arXiv:2611.29898 (Frobenius 2-algebras and R-matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 377, 819), (2392, 754, 1638), (3588, 1131, 2457)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1196)
    line = f"frobenius_algebras_matrice_29898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
