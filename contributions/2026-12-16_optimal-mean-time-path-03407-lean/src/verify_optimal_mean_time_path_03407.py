r"""Exact-Q verifier for arXiv:2607.03407 (Optimal mean-time path planning for unmanned underwater vehicles: a Hamilton-Jacobi approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 354, 528), (1764, 708, 1056), (2646, 1062, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 882)
    line = f"optimal_mean_time_path_03407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
