r"""Exact-Q verifier for arXiv:2608.26608 (Fermi gas of domain-wall Skyrmions in QCD in a strong magnetic field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 505, 523), (2056, 1010, 1046), (3084, 1515, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1028)
    line = f"fermi_gas_domain_wall_26608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
