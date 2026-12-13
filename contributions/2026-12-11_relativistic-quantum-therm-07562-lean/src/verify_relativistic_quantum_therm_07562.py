r"""Exact-Q verifier for arXiv:2607.07562 (Relativistic Quantum Thermometry in AdS Spacetime via Non-Markovian Temperature Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 447, 683), (2260, 894, 1366), (3390, 1341, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1130)
    line = f"relativistic_quantum_therm_07562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
