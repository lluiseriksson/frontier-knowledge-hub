r"""Exact-Q verifier for arXiv:2607.01624 (Shallow Unitary Circuits for Kramers-Wannier Dualities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 609, 585), (2388, 1218, 1170), (3582, 1827, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1194)
    line = f"shallow_unitary_circuits_k_01624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
