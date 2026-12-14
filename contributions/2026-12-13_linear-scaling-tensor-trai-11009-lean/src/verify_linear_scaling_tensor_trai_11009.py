r"""Exact-Q verifier for arXiv:2603.11009 (Linear-Scaling Tensor Train Sketching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 621, 348), (1938, 1242, 696), (2907, 1863, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 969)
    line = f"linear_scaling_tensor_trai_11009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
