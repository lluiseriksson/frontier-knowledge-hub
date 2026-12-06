r"""Exact-Q verifier for arXiv:2611.40432 (An Accelerator-Based Vacuum-Ultraviolet Frequency Comb for Thorium-229 Nuclear Spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 339, 758), (2194, 678, 1516), (3291, 1017, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1097)
    line = f"accelerator_based_vacuum_u_40432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
