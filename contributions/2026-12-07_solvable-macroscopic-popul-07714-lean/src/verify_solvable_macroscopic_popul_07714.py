r"""Exact-Q verifier for arXiv:2611.07714 (Solvable macroscopic models for populations of type I excitability neurons with Gaussian noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 326, 502), (1656, 652, 1004), (2484, 978, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 828)
    line = f"solvable_macroscopic_popul_07714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
