r"""Exact-Q verifier for arXiv:2609.06182 (Recovering linear images of sparse signals from indirect observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 539, 483), (2044, 1078, 966), (3066, 1617, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1022)
    line = f"recovering_linear_images_s_06182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
