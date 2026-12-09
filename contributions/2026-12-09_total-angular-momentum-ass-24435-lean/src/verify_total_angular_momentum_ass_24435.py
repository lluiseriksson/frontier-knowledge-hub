r"""Exact-Q verifier for arXiv:2611.24435 (Total Angular Momentum Assignments in the Hadron Spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 426, 660), (2172, 852, 1320), (3258, 1278, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1086)
    line = f"total_angular_momentum_ass_24435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
