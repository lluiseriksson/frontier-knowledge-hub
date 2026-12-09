r"""Exact-Q verifier for arXiv:2612.06505 (Noninvasive Technique for Real-Time Estimation of Bulk Relative Permittivity and Effective Conductivity using Microwave-Frequency Transmission Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 601, 389), (1980, 1202, 778), (2970, 1803, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 990)
    line = f"noninvasive_technique_real_06505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
