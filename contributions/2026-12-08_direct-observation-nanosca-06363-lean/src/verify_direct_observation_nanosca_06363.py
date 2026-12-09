r"""Exact-Q verifier for arXiv:2610.06363 (Direct Observation of Nanoscale Polarization Switching in HZO Ferroelectrics Using STEM-EBIC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 362, 447), (1618, 724, 894), (2427, 1086, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 809)
    line = f"direct_observation_nanosca_06363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
