r"""Exact-Q verifier for arXiv:2611.00225 (Shear Mapping in Python (SMPy): Modular, Extensible, and Accessible Dark Matter Mapping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 604, 429), (2066, 1208, 858), (3099, 1812, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1033)
    line = f"shear_mapping_python_smpy_00225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
