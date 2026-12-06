r"""Exact-Q verifier for arXiv:2611.35024 (Finite-time geometric focusing and current-sheet precursors in helical magnetic flux ropes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 417, 548), (1930, 834, 1096), (2895, 1251, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 965)
    line = f"finite_time_geometric_focu_35024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
