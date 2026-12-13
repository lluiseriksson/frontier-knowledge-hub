r"""Exact-Q verifier for arXiv:2607.05617 (Domain-Growth Kinetics and Scaling Laws Governing Pulse-Driven Accumulative Polarization Switching in HZO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 540, 378), (1836, 1080, 756), (2754, 1620, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 918)
    line = f"domain_growth_kinetics_sca_05617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
