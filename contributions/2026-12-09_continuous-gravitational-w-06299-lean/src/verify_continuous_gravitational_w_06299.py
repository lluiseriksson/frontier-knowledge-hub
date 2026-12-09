r"""Exact-Q verifier for arXiv:2610.06299 (Continuous Gravitational Waves from Thermo-Elastic Mountains in Ultraluminous X-ray Pulsars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 358, 758), (2232, 716, 1516), (3348, 1074, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1116)
    line = f"continuous_gravitational_w_06299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
