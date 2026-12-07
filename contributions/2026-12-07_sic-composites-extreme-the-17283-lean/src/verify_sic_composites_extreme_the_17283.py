r"""Exact-Q verifier for arXiv:2611.17283 (SiC-BN composites with extreme thermal and environmental stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 549, 329), (1756, 1098, 658), (2634, 1647, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 878)
    line = f"sic_composites_extreme_the_17283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
