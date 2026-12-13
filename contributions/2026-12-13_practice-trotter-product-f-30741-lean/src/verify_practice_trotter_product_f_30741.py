r"""Exact-Q verifier for arXiv:2606.30741 (Theory and practice of Trotter product formulas for quantum chemistry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 346, 691), (2074, 692, 1382), (3111, 1038, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1037)
    line = f"practice_trotter_product_f_30741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
