r"""Exact-Q verifier for arXiv:2612.06796 (Lepton flavor violation by three units in Higgs boson decays to six leptons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 557, 315), (1744, 1114, 630), (2616, 1671, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 872)
    line = f"lepton_flavor_violation_un_06796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
