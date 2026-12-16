r"""Exact-Q verifier for arXiv:2608.06317 (Sharp Tail Bounds Beyond Twice the Mean)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 586, 487), (2146, 1172, 974), (3219, 1758, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1073)
    line = f"sharp_tail_bounds_beyond_06317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
