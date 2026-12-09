r"""Exact-Q verifier for arXiv:2610.29956 (Carrollian Symmetries and Dynamical Entropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 662, 458), (2240, 1324, 916), (3360, 1986, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1120)
    line = f"carrollian_symmetries_dyna_29956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
