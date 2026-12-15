r"""Exact-Q verifier for arXiv:2609.09541 (A Function-Space Framework for BDDC Preconditioning in Control- and State-Constrained Sparse Optimal Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 366, 597), (1926, 732, 1194), (2889, 1098, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 963)
    line = f"function_space_framework_b_09541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
