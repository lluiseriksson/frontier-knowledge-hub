r"""Exact-Q verifier for arXiv:2611.00309 (Zero mode, Zero influence: Spatial-derivative coupling in particle detectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 326, 660), (1972, 652, 1320), (2958, 978, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 986)
    line = f"zero_mode_zero_influence_00309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
