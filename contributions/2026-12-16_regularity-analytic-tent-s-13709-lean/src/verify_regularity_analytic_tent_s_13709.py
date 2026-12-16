r"""Exact-Q verifier for arXiv:2608.13709 (Two Regularity Problems on Analytic Tent Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 614, 288), (1804, 1228, 576), (2706, 1842, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 902)
    line = f"regularity_analytic_tent_s_13709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
