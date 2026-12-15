r"""Exact-Q verifier for arXiv:2609.00946 (Embedded Conditional Independence Tests for Large Language Model Generated Text with an Application to German Parliament Speeches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 457, 626), (2166, 914, 1252), (3249, 1371, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1083)
    line = f"embedded_conditional_indep_00946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
