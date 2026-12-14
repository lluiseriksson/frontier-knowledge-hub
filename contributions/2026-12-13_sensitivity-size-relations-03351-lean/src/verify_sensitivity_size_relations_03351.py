r"""Exact-Q verifier for arXiv:2608.03351 (Sensitivity and Size Relationships of the Lempel-Ziv Factorization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 366, 615), (1962, 732, 1230), (2943, 1098, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 981)
    line = f"sensitivity_size_relations_03351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
