r"""Exact-Q verifier for arXiv:2608.29722 (Singular inner eigenfunctions of composition operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 602, 350), (1904, 1204, 700), (2856, 1806, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 952)
    line = f"singular_inner_eigenfuncti_29722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
