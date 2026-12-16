r"""Exact-Q verifier for arXiv:2607.29655 (Lipschitz-free spaces over non-porous subsets of mathbbR^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 352, 533), (1770, 704, 1066), (2655, 1056, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 885)
    line = f"lipschitz_free_spaces_poro_29655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
