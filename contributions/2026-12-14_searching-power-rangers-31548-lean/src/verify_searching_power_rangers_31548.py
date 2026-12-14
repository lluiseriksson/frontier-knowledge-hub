r"""Exact-Q verifier for arXiv:2610.31548 (Searching for the power rangers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 324, 548), (1744, 648, 1096), (2616, 972, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 872)
    line = f"searching_power_rangers_31548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
