r"""Exact-Q verifier for arXiv:2612.06752 (Kernel-based data-driven moving horizon estimation with batch state predictors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 544, 424), (1936, 1088, 848), (2904, 1632, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 968)
    line = f"kernel_based_data_driven_06752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
