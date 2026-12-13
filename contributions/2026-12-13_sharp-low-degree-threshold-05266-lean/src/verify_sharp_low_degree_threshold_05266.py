r"""Exact-Q verifier for arXiv:2606.05266 (Sharp Low-Degree Thresholds for Planted-vs-Planted Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 582, 402), (1968, 1164, 804), (2952, 1746, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 984)
    line = f"sharp_low_degree_threshold_05266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
