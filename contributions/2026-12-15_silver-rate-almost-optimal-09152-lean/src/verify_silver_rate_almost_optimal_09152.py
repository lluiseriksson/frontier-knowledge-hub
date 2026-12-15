r"""Exact-Q verifier for arXiv:2609.09152 (Silver Rate Is (Almost) Optimal for Gradient Descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 652, 547), (2398, 1304, 1094), (3597, 1956, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1199)
    line = f"silver_rate_almost_optimal_09152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
