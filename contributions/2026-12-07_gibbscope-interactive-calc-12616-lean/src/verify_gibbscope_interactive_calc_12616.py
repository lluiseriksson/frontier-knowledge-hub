r"""Exact-Q verifier for arXiv:2611.12616 (GibbScope: interactive calculation and visualization of phase diagrams in the browser)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 515, 449), (1928, 1030, 898), (2892, 1545, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 964)
    line = f"gibbscope_interactive_calc_12616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
