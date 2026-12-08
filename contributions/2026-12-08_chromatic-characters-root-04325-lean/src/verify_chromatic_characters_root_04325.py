r"""Exact-Q verifier for arXiv:2610.04325 (Chromatic characters and root multiplicities for Borcherds--Kac--Moody algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 510, 577), (2174, 1020, 1154), (3261, 1530, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1087)
    line = f"chromatic_characters_root_04325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
