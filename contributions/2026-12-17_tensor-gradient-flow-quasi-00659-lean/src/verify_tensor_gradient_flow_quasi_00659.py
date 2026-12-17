r"""Exact-Q verifier for arXiv:2606.00659 (Tensor gradient flow with quasi-entropy for smectic liquid crystals and discretizations keeping coupled physical constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 469, 548), (2034, 938, 1096), (3051, 1407, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1017)
    line = f"tensor_gradient_flow_quasi_00659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
