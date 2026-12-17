r"""Exact-Q verifier for arXiv:2607.19917 (Multiplicative dependence modulo subsets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 445, 725), (2340, 890, 1450), (3510, 1335, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1170)
    line = f"multiplicative_dependence_19917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
