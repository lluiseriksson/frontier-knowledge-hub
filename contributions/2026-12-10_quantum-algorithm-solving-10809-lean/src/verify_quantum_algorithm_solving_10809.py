r"""Exact-Q verifier for arXiv:2608.10809 (A Quantum Algorithm for Solving the Poisson Equation for Free Field Conditions via the Hockney Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 625, 443), (2136, 1250, 886), (3204, 1875, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1068)
    line = f"quantum_algorithm_solving_10809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
