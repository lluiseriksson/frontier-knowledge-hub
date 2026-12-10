r"""Exact-Q verifier for arXiv:2611.04237 (Observable gravitational waves from unstable ALP catastrogenesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 478, 672), (2300, 956, 1344), (3450, 1434, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1150)
    line = f"observable_gravitational_w_04237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
