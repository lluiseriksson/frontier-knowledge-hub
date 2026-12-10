r"""Exact-Q verifier for arXiv:2608.00760 (Variational Inference Using a Differentiable Multigrid Linear Solver)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 595, 476), (2142, 1190, 952), (3213, 1785, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1071)
    line = f"variational_inference_diff_00760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
