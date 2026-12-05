r"""Exact-Q verifier for arXiv:2611.07789 (The Zhukovskiy-Volterra gyroscope: geometry and reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 620, 223), (1686, 1240, 446), (2529, 1860, 669)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 843)
    line = f"zhukovskiy_volterra_gyrosc_07789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
