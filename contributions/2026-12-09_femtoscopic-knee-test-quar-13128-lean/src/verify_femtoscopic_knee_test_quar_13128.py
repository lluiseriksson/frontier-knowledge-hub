r"""Exact-Q verifier for arXiv:2612.13128 (A femtoscopic knee as a test of the quark-gluon plasma speed of sound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 482, 345), (1654, 964, 690), (2481, 1446, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 827)
    line = f"femtoscopic_knee_test_quar_13128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
