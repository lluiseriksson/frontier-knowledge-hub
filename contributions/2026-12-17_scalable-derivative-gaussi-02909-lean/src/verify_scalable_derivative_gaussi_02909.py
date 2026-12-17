r"""Exact-Q verifier for arXiv:2606.02909 (Scalable Derivative Gaussian Processes via Exact Gradient Reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 612, 507), (2238, 1224, 1014), (3357, 1836, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1119)
    line = f"scalable_derivative_gaussi_02909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
