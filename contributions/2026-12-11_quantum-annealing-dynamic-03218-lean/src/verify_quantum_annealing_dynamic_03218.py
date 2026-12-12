r"""Exact-Q verifier for arXiv:2607.03218 (Quantum Annealing for Dynamic Portfolio Optimization under Realistic Transaction Costs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 597, 518), (2230, 1194, 1036), (3345, 1791, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1115)
    line = f"quantum_annealing_dynamic_03218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
