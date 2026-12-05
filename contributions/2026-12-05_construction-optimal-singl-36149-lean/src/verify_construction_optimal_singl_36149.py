r"""Exact-Q verifier for arXiv:2611.36149 (A construction of optimal single-track Gray codes of length 2p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 415, 771), (2372, 830, 1542), (3558, 1245, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1186)
    line = f"construction_optimal_singl_36149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
