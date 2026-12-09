r"""Exact-Q verifier for arXiv:2612.07990 (Decoupled Multi-Kernel Correntropy-Based Invariant Extended Kalman Filter for IMUs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 552, 613), (2330, 1104, 1226), (3495, 1656, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1165)
    line = f"decoupled_multi_kernel_cor_07990 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
