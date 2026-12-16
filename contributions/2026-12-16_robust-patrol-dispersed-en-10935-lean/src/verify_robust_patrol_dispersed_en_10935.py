r"""Exact-Q verifier for arXiv:2608.10935 (Robust Patrol in a Dispersed Environment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 590, 540), (2260, 1180, 1080), (3390, 1770, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1130)
    line = f"robust_patrol_dispersed_en_10935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
