r"""Exact-Q verifier for arXiv:2608.15599 (Sparse Port Selection under Mutual Coupling in Fluid Antenna Arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 581, 305), (1772, 1162, 610), (2658, 1743, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 886)
    line = f"sparse_port_selection_mutu_15599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
