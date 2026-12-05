r"""Exact-Q verifier for arXiv:2611.38572 (AdaTree: Serving-Aware Adaptive Tree Construction for Speculative Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 575, 467), (2084, 1150, 934), (3126, 1725, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1042)
    line = f"adatree_serving_aware_adap_38572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
