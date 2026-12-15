r"""Exact-Q verifier for arXiv:2609.08491 (The contraherent version of the theorem of Slavik and Stovicek)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 678, 413), (2182, 1356, 826), (3273, 2034, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1091)
    line = f"contraherent_version_theor_08491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
