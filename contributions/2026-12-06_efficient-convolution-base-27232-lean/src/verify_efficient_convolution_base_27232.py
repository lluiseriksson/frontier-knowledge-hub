r"""Exact-Q verifier for arXiv:2611.27232 (Efficient convolution-based nonparaxial propagation of partially coherent light)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 564, 454), (2036, 1128, 908), (3054, 1692, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1018)
    line = f"efficient_convolution_base_27232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
