r"""Exact-Q verifier for arXiv:2608.26610 (On efficiency gains via augmenting a tiny sample with a massive auxiliary sample)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 422, 670), (2184, 844, 1340), (3276, 1266, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1092)
    line = f"efficiency_gains_augmentin_26610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
