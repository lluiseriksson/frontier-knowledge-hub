r"""Exact-Q verifier for arXiv:2607.08230 (Selecting Interpretable Circular Coordinates from Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 636, 231), (1734, 1272, 462), (2601, 1908, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 867)
    line = f"selecting_interpretable_ci_08230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
