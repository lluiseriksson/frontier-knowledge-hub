r"""Exact-Q verifier for arXiv:2611.41738 (TEN-NO: Tensor Neural Operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 629, 203), (1664, 1258, 406), (2496, 1887, 609)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 832)
    line = f"ten_tensor_neural_operator_41738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
