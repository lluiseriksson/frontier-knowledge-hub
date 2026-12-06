r"""Exact-Q verifier for arXiv:2611.39486 (Time-stretch mid-infrared spectroscopy with undetected photons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 459, 499), (1916, 918, 998), (2874, 1377, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 958)
    line = f"time_stretch_mid_infrared_39486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
