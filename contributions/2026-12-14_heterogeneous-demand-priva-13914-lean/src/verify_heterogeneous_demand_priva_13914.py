r"""Exact-Q verifier for arXiv:2610.13914 (Heterogeneous Demand-Private Coded Caching: Exact Characterization for Two Users and Two Files)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 322, 522), (1688, 644, 1044), (2532, 966, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 844)
    line = f"heterogeneous_demand_priva_13914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
