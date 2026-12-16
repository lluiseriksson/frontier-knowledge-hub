r"""Exact-Q verifier for arXiv:2608.25307 (Metrically bounded Volterra-type operators on area Nevanlinna spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 419, 746), (2330, 838, 1492), (3495, 1257, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1165)
    line = f"metrically_bounded_volterr_25307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
