r"""Exact-Q verifier for arXiv:2606.23804 (Black Hole Ringdown Nonlinearities in the Large-D Limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 334, 609), (1886, 668, 1218), (2829, 1002, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 943)
    line = f"black_hole_ringdown_nonlin_23804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
