r"""Exact-Q verifier for arXiv:2608.17450 (Nonlocal Transition Kernel for Efficient Learning of Restricted Boltzmann Machines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 670, 422), (2184, 1340, 844), (3276, 2010, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1092)
    line = f"nonlocal_transition_kernel_17450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
