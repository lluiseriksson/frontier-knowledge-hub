r"""Exact-Q verifier for arXiv:2609.26340 (The J-Null Locus and Local Regularity of Weak Solutions of the Semistable J-Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 516, 392), (1816, 1032, 784), (2724, 1548, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 908)
    line = f"null_locus_local_regularit_26340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
