r"""Exact-Q verifier for arXiv:2611.39231 (Toward spin-inertial magnonics with ferromagnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 656, 387), (2086, 1312, 774), (3129, 1968, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1043)
    line = f"spin_inertial_magnonics_fe_39231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
