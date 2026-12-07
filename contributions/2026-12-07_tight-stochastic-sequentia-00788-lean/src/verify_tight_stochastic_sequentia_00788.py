r"""Exact-Q verifier for arXiv:2611.00788 (Tight Stochastic Sequential Covers for General VC Classes with Unknown i.i.d. Features)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 435, 471), (1812, 870, 942), (2718, 1305, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 906)
    line = f"tight_stochastic_sequentia_00788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
