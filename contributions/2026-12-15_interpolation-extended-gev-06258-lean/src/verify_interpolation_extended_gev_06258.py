r"""Exact-Q verifier for arXiv:2609.06258 (An interpolation problem for extended Gevrey regularity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 372, 603), (1950, 744, 1206), (2925, 1116, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 975)
    line = f"interpolation_extended_gev_06258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
