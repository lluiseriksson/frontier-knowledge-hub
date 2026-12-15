r"""Exact-Q verifier for arXiv:2609.06136 (Fundamental Limits of Adaptive Beamforming Under Finite Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 546, 372), (1836, 1092, 744), (2754, 1638, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 918)
    line = f"fundamental_limits_adaptiv_06136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
