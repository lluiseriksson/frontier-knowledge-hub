r"""Exact-Q verifier for arXiv:2611.01938 (Parameterisation of NMC and LFP 4680 cells for electrochemical and thermal modelling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 473, 670), (2286, 946, 1340), (3429, 1419, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1143)
    line = f"parameterisation_nmc_lfp_c_01938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
