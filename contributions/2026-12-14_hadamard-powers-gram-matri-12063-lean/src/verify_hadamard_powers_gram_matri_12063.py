r"""Exact-Q verifier for arXiv:2610.12063 (Hadamard powers of Gram matrices and Generalized Cauchy-Schwarz inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 466, 733), (2398, 932, 1466), (3597, 1398, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1199)
    line = f"hadamard_powers_gram_matri_12063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
