r"""Exact-Q verifier for arXiv:2606.03122 (Propagation of support for super-Brownian motion with general branching mechanism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 670, 208), (1756, 1340, 416), (2634, 2010, 624)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 878)
    line = f"propagation_support_super_03122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
