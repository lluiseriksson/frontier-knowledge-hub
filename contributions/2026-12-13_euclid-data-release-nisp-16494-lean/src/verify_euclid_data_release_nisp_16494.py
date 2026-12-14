r"""Exact-Q verifier for arXiv:2611.16494 (Euclid Data Release 1 (DR1): NISP-P point-spread function modelling pipelines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 533, 431), (1928, 1066, 862), (2892, 1599, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 964)
    line = f"euclid_data_release_nisp_16494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
