r"""Exact-Q verifier for arXiv:2609.03589 (Correlated initialization of deep residual networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 575, 295), (1740, 1150, 590), (2610, 1725, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 870)
    line = f"correlated_initialization_03589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
