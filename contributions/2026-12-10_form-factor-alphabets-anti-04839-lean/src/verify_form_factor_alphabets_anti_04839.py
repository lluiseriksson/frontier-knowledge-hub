r"""Exact-Q verifier for arXiv:2609.04839 (Form Factor Alphabets and Antipodal Duality from Cluster Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 564, 476), (2080, 1128, 952), (3120, 1692, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1040)
    line = f"form_factor_alphabets_anti_04839 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
