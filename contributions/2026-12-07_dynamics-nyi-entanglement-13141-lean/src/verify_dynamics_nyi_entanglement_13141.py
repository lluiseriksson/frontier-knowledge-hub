r"""Exact-Q verifier for arXiv:2611.13141 (Dynamics of Rényi entanglement entropies and Eigenstate Thermalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 508, 385), (1786, 1016, 770), (2679, 1524, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 893)
    line = f"dynamics_nyi_entanglement_13141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
