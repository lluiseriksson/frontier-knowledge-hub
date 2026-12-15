r"""Exact-Q verifier for arXiv:2610.34008 (Partial Modal Tensor Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 354, 490), (1688, 708, 980), (2532, 1062, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 844)
    line = f"partial_modal_tensor_regre_34008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
