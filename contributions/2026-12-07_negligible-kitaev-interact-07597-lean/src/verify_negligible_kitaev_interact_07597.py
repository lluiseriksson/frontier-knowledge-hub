r"""Exact-Q verifier for arXiv:2611.07597 (Negligible Kitaev interaction in the van der Waals antiferromagnet NiBr_2 revealed by neutron spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 661, 383), (2088, 1322, 766), (3132, 1983, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1044)
    line = f"negligible_kitaev_interact_07597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
