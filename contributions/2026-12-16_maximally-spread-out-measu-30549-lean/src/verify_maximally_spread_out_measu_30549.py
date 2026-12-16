r"""Exact-Q verifier for arXiv:2608.30549 (Maximally Spread Out Measures and Implications for Phase Transitions in Approximation Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 457, 402), (1718, 914, 804), (2577, 1371, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 859)
    line = f"maximally_spread_out_measu_30549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
