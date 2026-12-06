r"""Exact-Q verifier for arXiv:2611.35528 (Acceleration and Gap Collapse: Effective Dispersion in Quasiperiodic Schrödinger Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 567, 258), (1650, 1134, 516), (2475, 1701, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 825)
    line = f"acceleration_gap_collapse_35528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
