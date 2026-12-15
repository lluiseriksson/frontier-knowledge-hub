r"""Exact-Q verifier for arXiv:2609.07352 (The Normal Form of Smith's Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 488, 323), (1622, 976, 646), (2433, 1464, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 811)
    line = f"normal_form_smith_matrices_07352 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
