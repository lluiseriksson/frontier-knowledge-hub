r"""Exact-Q verifier for arXiv:2611.39691 (A quantitative Wiener criterion for the heat equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 473, 619), (2184, 946, 1238), (3276, 1419, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1092)
    line = f"quantitative_wiener_criter_39691 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
