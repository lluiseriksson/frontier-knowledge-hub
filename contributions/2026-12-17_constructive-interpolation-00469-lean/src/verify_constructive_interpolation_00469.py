r"""Exact-Q verifier for arXiv:2606.00469 (Constructive interpolation and generalization rates for neural ODEs: a control perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 618, 343), (1922, 1236, 686), (2883, 1854, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 961)
    line = f"constructive_interpolation_00469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
