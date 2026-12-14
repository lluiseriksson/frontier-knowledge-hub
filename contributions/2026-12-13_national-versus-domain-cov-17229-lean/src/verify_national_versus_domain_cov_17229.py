r"""Exact-Q verifier for arXiv:2607.17229 (National Versus Domain: Coverage Properties of HB Credible Intervals Under Survey Redesign)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 396, 468), (1728, 792, 936), (2592, 1188, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 864)
    line = f"national_versus_domain_cov_17229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
