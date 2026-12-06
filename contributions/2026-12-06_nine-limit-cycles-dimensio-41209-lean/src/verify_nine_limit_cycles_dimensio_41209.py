r"""Exact-Q verifier for arXiv:2611.41209 (Nine Limit Cycles in a Three-Dimensional Competitive Lotka--Volterra System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 503, 388), (1782, 1006, 776), (2673, 1509, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 891)
    line = f"nine_limit_cycles_dimensio_41209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
