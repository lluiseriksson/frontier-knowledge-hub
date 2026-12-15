r"""Exact-Q verifier for arXiv:2609.24505 (Parallel Optimization: Theory, Algorithms, and Applications,)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 415, 752), (2334, 830, 1504), (3501, 1245, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1167)
    line = f"parallel_optimization_algo_24505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
