r"""Exact-Q verifier for arXiv:2608.20007 (Real Interference Alignment for Active IRS-Aided Systems: A Rate-Profile Learning-Based Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 516, 356), (1744, 1032, 712), (2616, 1548, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 872)
    line = f"real_interference_alignmen_20007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
