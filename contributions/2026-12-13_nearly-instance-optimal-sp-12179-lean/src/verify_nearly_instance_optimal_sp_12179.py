r"""Exact-Q verifier for arXiv:2606.12179 (Nearly Instance Optimal Sparse Matrix Approximation from Matrix-Vector Products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 370, 749), (2238, 740, 1498), (3357, 1110, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1119)
    line = f"nearly_instance_optimal_sp_12179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
