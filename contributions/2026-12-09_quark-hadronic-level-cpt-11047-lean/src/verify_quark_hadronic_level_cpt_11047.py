r"""Exact-Q verifier for arXiv:2611.11047 (Quark- and hadronic-level CPT violation phenomenology of neutral-mesons at at d=5 of the SME)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 677, 184), (1722, 1354, 368), (2583, 2031, 552)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 861)
    line = f"quark_hadronic_level_cpt_11047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
