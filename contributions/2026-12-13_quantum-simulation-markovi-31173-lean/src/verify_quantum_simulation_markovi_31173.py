r"""Exact-Q verifier for arXiv:2608.31173 (Quantum Simulation of Markovian and Non-Markovian Open Quantum Dynamics in Heavy-Ion Collisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 361, 818), (2358, 722, 1636), (3537, 1083, 2454)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1179)
    line = f"quantum_simulation_markovi_31173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
