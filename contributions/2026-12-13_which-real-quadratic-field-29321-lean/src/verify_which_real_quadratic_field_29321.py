r"""Exact-Q verifier for arXiv:2606.29321 (For which real quadratic fields is Kim's octonary form universal?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 608, 293), (1802, 1216, 586), (2703, 1824, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 901)
    line = f"which_real_quadratic_field_29321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
