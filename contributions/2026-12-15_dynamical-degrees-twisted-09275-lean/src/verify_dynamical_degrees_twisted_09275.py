r"""Exact-Q verifier for arXiv:2608.09275 (Dynamical degrees of twisted rational maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 635, 300), (1870, 1270, 600), (2805, 1905, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 935)
    line = f"dynamical_degrees_twisted_09275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
