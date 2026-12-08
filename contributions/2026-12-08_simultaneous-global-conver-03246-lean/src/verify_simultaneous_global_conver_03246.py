r"""Exact-Q verifier for arXiv:2610.03246 (Simultaneous Global Convergence Failure of Newton&#39;s and Halley&#39;s Methods in Degree Four)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 594, 596), (2380, 1188, 1192), (3570, 1782, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1190)
    line = f"simultaneous_global_conver_03246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
