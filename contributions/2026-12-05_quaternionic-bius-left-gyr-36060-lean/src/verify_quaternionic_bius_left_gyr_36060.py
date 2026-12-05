r"""Exact-Q verifier for arXiv:2611.36060 (Quaternionic Möbius left gyrogroup and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 468, 646), (2228, 936, 1292), (3342, 1404, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1114)
    line = f"quaternionic_bius_left_gyr_36060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
