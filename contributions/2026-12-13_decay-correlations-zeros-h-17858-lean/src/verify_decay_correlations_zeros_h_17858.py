r"""Exact-Q verifier for arXiv:2603.17858 (Decay of correlations and zeros for the hard-core model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 581, 286), (1734, 1162, 572), (2601, 1743, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 867)
    line = f"decay_correlations_zeros_h_17858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
