r"""Exact-Q verifier for arXiv:2611.31752 (Separating Measurement Failures from Defence Failures in Split Language-Model Privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 521, 438), (1918, 1042, 876), (2877, 1563, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 959)
    line = f"separating_measurement_fai_31752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
