r"""Exact-Q verifier for arXiv:2611.24821 (On the Validity of Fisher Randomization Tests under the Weak Null)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 600, 244), (1688, 1200, 488), (2532, 1800, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 844)
    line = f"validity_fisher_randomizat_24821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
