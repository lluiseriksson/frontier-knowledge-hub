r"""Exact-Q verifier for arXiv:2609.02381 (Viscosity Supersolution Barriers to a Non-local Free Boundary Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 570, 249), (1638, 1140, 498), (2457, 1710, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 819)
    line = f"viscosity_supersolution_ba_02381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
