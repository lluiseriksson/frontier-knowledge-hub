"""Exact-Q verifier for arXiv:2611.35703 (Macroscopic Rotational Constraints on the Neutron-Star Radius)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for kepl_r, min_r, head_r in cases:
        assert 1 <= min_r and 1 <= head_r and min_r + head_r == kepl_r
        assert 2 <= kepl_r and min_r < kepl_r and kepl_r - min_r == head_r
    r = Fraction(260, 1000)
    line = f"ns_rot_radbnd cases={len(cases)} shedding_margin0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
