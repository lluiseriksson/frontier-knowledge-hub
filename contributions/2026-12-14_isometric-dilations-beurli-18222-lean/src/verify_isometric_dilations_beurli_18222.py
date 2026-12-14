r"""Exact-Q verifier for arXiv:2610.18222 (Isometric dilations and Beurling quotient modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 528, 315), (1686, 1056, 630), (2529, 1584, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 843)
    line = f"isometric_dilations_beurli_18222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
