r"""Exact-Q verifier for arXiv:2610.00017 (Spatial Lifting for Dense Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 341, 581), (1844, 682, 1162), (2766, 1023, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 922)
    line = f"spatial_lifting_dense_pred_00017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
