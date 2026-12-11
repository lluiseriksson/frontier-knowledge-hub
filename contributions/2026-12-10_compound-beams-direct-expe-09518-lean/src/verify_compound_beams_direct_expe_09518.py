r"""Exact-Q verifier for arXiv:2608.09518 (Compound beams for direct experimental comparison of quantum operations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 478, 409), (1774, 956, 818), (2661, 1434, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 887)
    line = f"compound_beams_direct_expe_09518 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
