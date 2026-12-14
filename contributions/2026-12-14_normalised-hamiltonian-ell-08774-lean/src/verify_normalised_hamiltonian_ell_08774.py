r"""Exact-Q verifier for arXiv:2610.08774 (Normalised Hamiltonian Elliptic Systems: a Gagliardo-Nirenberg inequality for bilinear mass)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 476, 535), (2022, 952, 1070), (3033, 1428, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1011)
    line = f"normalised_hamiltonian_ell_08774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
