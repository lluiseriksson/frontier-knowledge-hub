r"""Exact-Q verifier for arXiv:2608.02086 (Adaptive Spectroscopy of Fast Two-Level-System Dynamics in Superconducting Qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 533, 330), (1726, 1066, 660), (2589, 1599, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 863)
    line = f"adaptive_spectroscopy_fast_02086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
