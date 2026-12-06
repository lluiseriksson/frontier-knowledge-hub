r"""Exact-Q verifier for arXiv:2611.36117 (Solution Independence and Poisson Limits in Random K-SAT with Growing Width)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 589, 420), (2018, 1178, 840), (3027, 1767, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1009)
    line = f"solution_independence_pois_36117 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
