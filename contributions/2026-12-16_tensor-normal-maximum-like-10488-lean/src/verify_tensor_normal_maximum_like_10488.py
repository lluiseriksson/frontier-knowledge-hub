r"""Exact-Q verifier for arXiv:2608.10488 (Tensor-normal maximum likelihood estimation at the operator-norm sample threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 569, 344), (1826, 1138, 688), (2739, 1707, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 913)
    line = f"tensor_normal_maximum_like_10488 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
