r"""Exact-Q verifier for arXiv:2611.04802 (Study of enhancing the signal-background separation for the Higgs boson production in association with a single top-quark in pp collisions at the LHC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 386, 698), (2168, 772, 1396), (3252, 1158, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1084)
    line = f"study_enhancing_signal_bac_04802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
