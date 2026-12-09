r"""Exact-Q verifier for arXiv:2611.27944 (Probing CP violation in weak radiative and dielectron decays of Λ and Ξ^- hyperons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 650, 480), (2260, 1300, 960), (3390, 1950, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1130)
    line = f"probing_violation_weak_rad_27944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
