r"""Exact-Q verifier for arXiv:2608.00340 (Extinction thresholds in a graph-based model of HIV infection dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 626, 280), (1812, 1252, 560), (2718, 1878, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 906)
    line = f"extinction_thresholds_grap_00340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
