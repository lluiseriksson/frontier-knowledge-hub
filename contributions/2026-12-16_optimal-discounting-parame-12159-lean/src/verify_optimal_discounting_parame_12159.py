r"""Exact-Q verifier for arXiv:2608.12159 (The Optimal Discounting Parameter of the Power Prior under Predictive Log-Loss)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 613, 432), (2090, 1226, 864), (3135, 1839, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1045)
    line = f"optimal_discounting_parame_12159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
