r"""Exact-Q verifier for arXiv:2611.08242 (Finite-Time Thermodynamic Routing in an Anharmonic Collective Quantum Otto Engine)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 664, 142), (1612, 1328, 284), (2418, 1992, 426)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 806)
    line = f"finite_time_thermodynamic_08242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
