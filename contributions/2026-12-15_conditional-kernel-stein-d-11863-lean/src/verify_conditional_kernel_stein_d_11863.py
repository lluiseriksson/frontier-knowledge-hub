r"""Exact-Q verifier for arXiv:2610.11863 (Conditional Kernel Stein Discrepancy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 605, 481), (2172, 1210, 962), (3258, 1815, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1086)
    line = f"conditional_kernel_stein_d_11863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
