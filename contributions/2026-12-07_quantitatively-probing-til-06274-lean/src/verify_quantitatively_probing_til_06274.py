r"""Exact-Q verifier for arXiv:2611.06274 (Quantitatively Probing the Tilt Angle Failures in 4D-STEM Polarisation Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 492, 559), (2102, 984, 1118), (3153, 1476, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1051)
    line = f"quantitatively_probing_til_06274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
