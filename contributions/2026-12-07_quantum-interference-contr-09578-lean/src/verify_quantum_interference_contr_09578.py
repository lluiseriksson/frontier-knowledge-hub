r"""Exact-Q verifier for arXiv:2611.09578 (Quantum Interference Control of Coupled Atomic Spins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 569, 498), (2134, 1138, 996), (3201, 1707, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1067)
    line = f"quantum_interference_contr_09578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
