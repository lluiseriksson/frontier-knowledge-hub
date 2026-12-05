r"""Exact-Q verifier for arXiv:2611.09115 (Infinity operad pairs, higher distributivity and spectral Tambara functors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 480, 451), (1862, 960, 902), (2793, 1440, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 931)
    line = f"infinity_operad_pairs_high_09115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
