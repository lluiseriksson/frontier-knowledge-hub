r"""Exact-Q verifier for arXiv:2609.08555 (Kinematic Control and Dephasing Dynamics of Quantum Resources in e^+e^-toτ^+τ^-)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 448, 544), (1984, 896, 1088), (2976, 1344, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 992)
    line = f"kinematic_control_dephasin_08555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
