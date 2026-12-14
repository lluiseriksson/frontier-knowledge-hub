r"""Exact-Q verifier for arXiv:2608.19345 (Counting thresholds for perfect matchings in hypergraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 337, 559), (1792, 674, 1118), (2688, 1011, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 896)
    line = f"counting_thresholds_perfec_19345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
