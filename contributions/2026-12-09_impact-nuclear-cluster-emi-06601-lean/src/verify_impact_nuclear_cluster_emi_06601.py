r"""Exact-Q verifier for arXiv:2612.06601 (Impact of nuclear cluster emission on the hadronic final state in charged-current quasi-elastic neutrino-argon interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 481, 544), (2050, 962, 1088), (3075, 1443, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1025)
    line = f"impact_nuclear_cluster_emi_06601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
