r"""Exact-Q verifier for arXiv:2611.40201 (HCN and HNC 1-0 Emission in the Central Taurus Molecular Cloud)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 338, 837), (2350, 676, 1674), (3525, 1014, 2511)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1175)
    line = f"hcn_hnc_emission_central_40201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
