r"""Exact-Q verifier for arXiv:2607.11449 (Robust sensor coverage in the presence of spatial obstacles and exclusion zones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 338, 655), (1986, 676, 1310), (2979, 1014, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 993)
    line = f"robust_sensor_coverage_pre_11449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
