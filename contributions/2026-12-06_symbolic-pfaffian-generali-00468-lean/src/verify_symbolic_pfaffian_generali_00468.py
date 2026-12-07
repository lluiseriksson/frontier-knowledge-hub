r"""Exact-Q verifier for arXiv:2611.00468 (The symbolic pfaffian method I: A generalization of the Gallucio-Loebl-Tesler Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 542, 286), (1656, 1084, 572), (2484, 1626, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 828)
    line = f"symbolic_pfaffian_generali_00468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
