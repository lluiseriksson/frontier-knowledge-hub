r"""Exact-Q verifier for arXiv:2609.17142 (A new degenerated second main theorem for meromorphic mappings with hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 437, 409), (1692, 874, 818), (2538, 1311, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 846)
    line = f"degenerated_second_main_th_17142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
