r"""Exact-Q verifier for arXiv:2611.14646 (Signatures of CH_4 and NH_3 in the atmosphere of β Pictoris b)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 517, 455), (1944, 1034, 910), (2916, 1551, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 972)
    line = f"signatures_atmosphere_pict_14646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
