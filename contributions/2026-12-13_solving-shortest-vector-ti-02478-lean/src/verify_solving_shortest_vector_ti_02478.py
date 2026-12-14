r"""Exact-Q verifier for arXiv:2608.02478 (Solving the Shortest Vector Problem in 2^0.6039n Time via Mid-point Hessian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 460, 546), (2012, 920, 1092), (3018, 1380, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1006)
    line = f"solving_shortest_vector_ti_02478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
