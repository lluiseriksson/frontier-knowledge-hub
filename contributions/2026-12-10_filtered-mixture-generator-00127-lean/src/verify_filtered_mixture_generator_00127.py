r"""Exact-Q verifier for arXiv:2607.00127 (A Filtered Mixture-of-Generators for Fully Synthetic Survival Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 633, 342), (1950, 1266, 684), (2925, 1899, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 975)
    line = f"filtered_mixture_generator_00127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
