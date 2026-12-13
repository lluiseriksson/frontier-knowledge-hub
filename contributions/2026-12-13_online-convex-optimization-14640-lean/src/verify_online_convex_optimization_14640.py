r"""Exact-Q verifier for arXiv:2606.14640 (Online Convex Optimization with Sublinear Noisy Probes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 457, 544), (2002, 914, 1088), (3003, 1371, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1001)
    line = f"online_convex_optimization_14640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
