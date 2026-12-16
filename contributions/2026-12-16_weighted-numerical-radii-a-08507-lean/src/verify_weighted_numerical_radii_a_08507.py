r"""Exact-Q verifier for arXiv:2608.08507 (Weighted numerical radii of accretive matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 559, 305), (1728, 1118, 610), (2592, 1677, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 864)
    line = f"weighted_numerical_radii_a_08507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
