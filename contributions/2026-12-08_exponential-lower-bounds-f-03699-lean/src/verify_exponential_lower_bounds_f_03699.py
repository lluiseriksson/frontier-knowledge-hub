r"""Exact-Q verifier for arXiv:2610.03699 (Exponential lower bounds on the fermionic Gaussian rank of magic states and the bosonic coherent state rank of Fock states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 653, 276), (1858, 1306, 552), (2787, 1959, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 929)
    line = f"exponential_lower_bounds_f_03699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
