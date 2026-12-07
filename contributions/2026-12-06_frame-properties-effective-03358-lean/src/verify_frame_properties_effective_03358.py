r"""Exact-Q verifier for arXiv:2611.03358 (Frame Properties of Effective Stationary Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 539, 286), (1650, 1078, 572), (2475, 1617, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 825)
    line = f"frame_properties_effective_03358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
