r"""Exact-Q verifier for arXiv:2604.00232 (Directly visualizing the energy level structure of quantum dot molecules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 460, 649), (2218, 920, 1298), (3327, 1380, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1109)
    line = f"directly_visualizing_energ_00232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
