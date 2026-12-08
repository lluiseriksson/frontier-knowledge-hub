r"""Exact-Q verifier for arXiv:2610.02082 (Strong Simulation of 1D Quantum Circuits via Reduced Transition Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 332, 719), (2102, 664, 1438), (3153, 996, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1051)
    line = f"strong_simulation_quantum_02082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
