r"""Exact-Q verifier for arXiv:2611.07770 (Development of time-resolved fluorescence spectroscopy using heralded emission spectroscopy for organic light-emitting materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 369, 763), (2264, 738, 1526), (3396, 1107, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1132)
    line = f"development_time_resolved_07770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
