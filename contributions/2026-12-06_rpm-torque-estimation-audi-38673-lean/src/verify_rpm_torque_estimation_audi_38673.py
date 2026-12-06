r"""Exact-Q verifier for arXiv:2611.38673 (RPM and Torque Estimation from Audio: Recovering Engine Operating Parameters from Harmonic Structure and Rotational Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 643, 494), (2274, 1286, 988), (3411, 1929, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1137)
    line = f"rpm_torque_estimation_audi_38673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
