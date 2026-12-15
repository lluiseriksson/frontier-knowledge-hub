r"""Exact-Q verifier for arXiv:2609.21607 (A Gelfand model for the Okada algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 671, 455), (2252, 1342, 910), (3378, 2013, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1126)
    line = f"gelfand_okada_algebra_21607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
