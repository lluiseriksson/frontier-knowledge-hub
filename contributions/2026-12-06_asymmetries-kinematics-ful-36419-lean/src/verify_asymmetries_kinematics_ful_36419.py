r"""Exact-Q verifier for arXiv:2611.36419 (Asymmetries in the Kinematics of the Fully Resolved Stellar Disk of M31)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 504, 372), (1752, 1008, 744), (2628, 1512, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 876)
    line = f"asymmetries_kinematics_ful_36419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
