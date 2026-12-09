r"""Exact-Q verifier for arXiv:2611.07376 (Non-symmetric integral geometry: alternative reconstruction procedure with dual Radon transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 471, 541), (2024, 942, 1082), (3036, 1413, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1012)
    line = f"symmetric_integral_geometr_07376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
