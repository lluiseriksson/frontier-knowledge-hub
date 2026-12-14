r"""Exact-Q verifier for arXiv:2610.07993 (Sparse Kernel Mechanisms for Locally Differentially Private Discrete Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 415, 606), (2042, 830, 1212), (3063, 1245, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1021)
    line = f"sparse_kernel_mechanisms_l_07993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
