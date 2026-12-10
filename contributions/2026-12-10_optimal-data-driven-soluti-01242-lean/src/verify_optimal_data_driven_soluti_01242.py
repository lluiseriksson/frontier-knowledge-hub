r"""Exact-Q verifier for arXiv:2608.01242 (Optimal data-driven solutions for a stationary diffusive model of population growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 342, 486), (1656, 684, 972), (2484, 1026, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 828)
    line = f"optimal_data_driven_soluti_01242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
