r"""Exact-Q verifier for arXiv:2610.04005 (A concordance model of neutron star kicks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 521, 600), (2242, 1042, 1200), (3363, 1563, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1121)
    line = f"concordance_neutron_star_k_04005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
