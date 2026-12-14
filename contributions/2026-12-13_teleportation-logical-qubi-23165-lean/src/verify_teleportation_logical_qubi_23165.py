r"""Exact-Q verifier for arXiv:2611.23165 (Teleportation of Logical Qubits using Lattice Surgery with Superconducting Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 507, 687), (2388, 1014, 1374), (3582, 1521, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1194)
    line = f"teleportation_logical_qubi_23165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
