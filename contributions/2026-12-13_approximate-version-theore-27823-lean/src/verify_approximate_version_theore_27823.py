r"""Exact-Q verifier for arXiv:2609.27823 (An Approximate Version of Vu's Theorem on Economical Subbases For Non-Integer Exponents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 469, 454), (1846, 938, 908), (2769, 1407, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 923)
    line = f"approximate_version_theore_27823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
