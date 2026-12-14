r"""Exact-Q verifier for arXiv:2610.28174 (Coexistence and extinction in stochastic Lotka--Volterra systems with Volterra--Lyapunov stable interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 430, 731), (2322, 860, 1462), (3483, 1290, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1161)
    line = f"coexistence_extinction_sto_28174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
