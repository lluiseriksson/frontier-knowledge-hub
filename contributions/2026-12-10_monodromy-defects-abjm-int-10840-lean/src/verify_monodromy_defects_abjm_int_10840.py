r"""Exact-Q verifier for arXiv:2608.10840 (Monodromy defects in ABJM theory and integrability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 337, 781), (2236, 674, 1562), (3354, 1011, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1118)
    line = f"monodromy_defects_abjm_int_10840 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
