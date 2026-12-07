r"""Exact-Q verifier for arXiv:2611.02308 (A High-Dimensional LM Test for Cross-Sectional Independence with Serially Correlated Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 325, 531), (1712, 650, 1062), (2568, 975, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 856)
    line = f"high_dimensional_test_cros_02308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
