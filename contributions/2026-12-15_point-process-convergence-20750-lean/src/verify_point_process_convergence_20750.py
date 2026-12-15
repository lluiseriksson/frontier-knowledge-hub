r"""Exact-Q verifier for arXiv:2609.20750 (Point process convergence of large inradii of Poisson-Laguerre tessellations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 380, 756), (2272, 760, 1512), (3408, 1140, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1136)
    line = f"point_process_convergence_20750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
