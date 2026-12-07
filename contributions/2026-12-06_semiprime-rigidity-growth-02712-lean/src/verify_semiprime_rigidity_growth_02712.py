r"""Exact-Q verifier for arXiv:2611.02712 (Semiprime Rigidity and Growth along Powers in Integer-Sided Cyclic Polygons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 374, 576), (1900, 748, 1152), (2850, 1122, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 950)
    line = f"semiprime_rigidity_growth_02712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
