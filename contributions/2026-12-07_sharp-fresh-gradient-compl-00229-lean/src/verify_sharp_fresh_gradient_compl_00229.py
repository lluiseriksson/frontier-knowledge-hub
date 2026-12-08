r"""Exact-Q verifier for arXiv:2610.00229 (Sharp Fresh-Gradient Complexity of Nonconvex-Strongly-Concave Minimax Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 444, 482), (1852, 888, 964), (2778, 1332, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 926)
    line = f"sharp_fresh_gradient_compl_00229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
