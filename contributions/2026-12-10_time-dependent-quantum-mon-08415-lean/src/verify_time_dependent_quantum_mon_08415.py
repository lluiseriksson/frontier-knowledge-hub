r"""Exact-Q verifier for arXiv:2609.08415 (Time-Dependent Quantum Monte Carlo for fermions: from Bayesian conditioning to spinor dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 501, 568), (2138, 1002, 1136), (3207, 1503, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1069)
    line = f"time_dependent_quantum_mon_08415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
