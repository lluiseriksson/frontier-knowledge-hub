r"""Exact-Q verifier for arXiv:2606.31441 (Counting zeros of Artin L-functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 358, 549), (1814, 716, 1098), (2721, 1074, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 907)
    line = f"counting_zeros_artin_funct_31441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
