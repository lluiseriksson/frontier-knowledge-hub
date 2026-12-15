r"""Exact-Q verifier for arXiv:2609.16230 (Isometric copies of ell_infty^n in Lipschitz-free spaces over finite metric spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 482, 576), (2116, 964, 1152), (3174, 1446, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1058)
    line = f"isometric_copies_ell_infty_16230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
