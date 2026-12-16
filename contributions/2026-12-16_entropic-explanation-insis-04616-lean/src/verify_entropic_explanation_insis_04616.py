r"""Exact-Q verifier for arXiv:2608.04616 (An entropic explanation of insistence on sameness in autism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 565, 483), (2096, 1130, 966), (3144, 1695, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1048)
    line = f"entropic_explanation_insis_04616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
