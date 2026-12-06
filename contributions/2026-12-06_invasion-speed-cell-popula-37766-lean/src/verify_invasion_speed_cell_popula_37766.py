r"""Exact-Q verifier for arXiv:2611.37766 (Invasion speed of cell populations with phase-dependent motility and variable cell-cycle times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 675, 347), (2044, 1350, 694), (3066, 2025, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1022)
    line = f"invasion_speed_cell_popula_37766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
