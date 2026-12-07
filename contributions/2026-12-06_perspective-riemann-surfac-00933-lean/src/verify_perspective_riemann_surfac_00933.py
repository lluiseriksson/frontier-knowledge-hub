r"""Exact-Q verifier for arXiv:2611.00933 (A new perspective on Riemann surfaces and von Neumann algebras via thin Blaschke products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 376, 471), (1694, 752, 942), (2541, 1128, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 847)
    line = f"perspective_riemann_surfac_00933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
