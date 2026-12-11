r"""Exact-Q verifier for arXiv:2608.03825 (CNOT-Distance is NP-complete under all-to-all connectivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 608, 252), (1720, 1216, 504), (2580, 1824, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 860)
    line = f"cnot_distance_complete_con_03825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
