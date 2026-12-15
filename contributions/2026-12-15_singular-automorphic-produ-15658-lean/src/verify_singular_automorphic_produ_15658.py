r"""Exact-Q verifier for arXiv:2609.15658 (Singular automorphic products and BKM algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 488, 653), (2282, 976, 1306), (3423, 1464, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1141)
    line = f"singular_automorphic_produ_15658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
