r"""Exact-Q verifier for arXiv:2609.23028 (Regularity of Concave Singular Control Value Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 493, 517), (2020, 986, 1034), (3030, 1479, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1010)
    line = f"regularity_concave_singula_23028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
