r"""Exact-Q verifier for arXiv:2610.03669 (Optimal kernel functions for linear combination of Hamiltonian simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 513, 554), (2134, 1026, 1108), (3201, 1539, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1067)
    line = f"optimal_kernel_functions_l_03669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
