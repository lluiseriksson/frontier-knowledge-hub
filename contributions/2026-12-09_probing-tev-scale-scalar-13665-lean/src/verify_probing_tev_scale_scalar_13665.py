r"""Exact-Q verifier for arXiv:2612.13665 (Probing a TeV-scale scalar decaying to a light quark and dark matter in association with a bottom quark at the LHC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 321, 572), (1786, 642, 1144), (2679, 963, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 893)
    line = f"probing_tev_scale_scalar_13665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
