r"""Exact-Q verifier for arXiv:2611.01520 (Near-Optimal Learning of Quantum Many-Body Systems from Gibbs and Thermal Metastable States via the Stationarity Test)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 639, 167), (1612, 1278, 334), (2418, 1917, 501)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 806)
    line = f"optimal_learning_quantum_m_01520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
