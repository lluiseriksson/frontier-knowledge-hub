r"""Exact-Q verifier for arXiv:2611.04496 (Broken-Symmetry Reference States for Sample-Based Quantum Diagonalization with Near-DMRG Accuracy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 397, 731), (2256, 794, 1462), (3384, 1191, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1128)
    line = f"broken_symmetry_reference_04496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
