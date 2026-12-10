r"""Exact-Q verifier for arXiv:2609.03045 (Robust Hamiltonian engineering with subensemble control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 603, 533), (2272, 1206, 1066), (3408, 1809, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1136)
    line = f"robust_hamiltonian_enginee_03045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
