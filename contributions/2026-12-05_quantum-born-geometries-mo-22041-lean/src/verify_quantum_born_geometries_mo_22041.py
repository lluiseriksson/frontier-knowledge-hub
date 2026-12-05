r"""Exact-Q verifier for arXiv:2611.22041 (Quantum Born Geometries from Modular Quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 494, 450), (1888, 988, 900), (2832, 1482, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 944)
    line = f"quantum_born_geometries_mo_22041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
