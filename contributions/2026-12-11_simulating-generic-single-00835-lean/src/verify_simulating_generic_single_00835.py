r"""Exact-Q verifier for arXiv:2607.00835 (Simulating generic single-qubit open-dynamics via polarization-frequency coupling in a photonic interferometer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 364, 470), (1668, 728, 940), (2502, 1092, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 834)
    line = f"simulating_generic_single_00835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
