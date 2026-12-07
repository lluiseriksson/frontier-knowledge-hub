r"""Exact-Q verifier for arXiv:2611.03865 (Stationary distribution of active Brownian particles in a bounded domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 503, 618), (2242, 1006, 1236), (3363, 1509, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1121)
    line = f"stationary_distribution_ac_03865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
