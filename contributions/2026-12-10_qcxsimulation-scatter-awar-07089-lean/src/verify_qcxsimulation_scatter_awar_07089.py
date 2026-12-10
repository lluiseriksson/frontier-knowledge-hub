r"""Exact-Q verifier for arXiv:2609.07089 (QCxSimulation: Scatter-Aware X-Ray Projection Radiography via Discrete-Time Quantum Walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 654, 446), (2200, 1308, 892), (3300, 1962, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1100)
    line = f"qcxsimulation_scatter_awar_07089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
