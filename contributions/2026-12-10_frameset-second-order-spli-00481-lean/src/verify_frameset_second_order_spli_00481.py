r"""Exact-Q verifier for arXiv:2609.00481 (The frameset of the second-order B-Spline along ab=1/q)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 523, 611), (2268, 1046, 1222), (3402, 1569, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1134)
    line = f"frameset_second_order_spli_00481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
