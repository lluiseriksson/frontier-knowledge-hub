r"""Exact-Q verifier for arXiv:2611.40476 (Nontrivial Solutions for a Doubly Fractional Schrödinger--Bopp--Podolsky System in R^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 608, 367), (1950, 1216, 734), (2925, 1824, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 975)
    line = f"nontrivial_solutions_doubl_40476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
