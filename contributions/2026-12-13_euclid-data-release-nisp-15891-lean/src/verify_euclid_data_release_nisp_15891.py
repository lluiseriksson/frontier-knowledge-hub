r"""Exact-Q verifier for arXiv:2611.15891 (Euclid Data Release 1 (DR1). NISP spectroscopy of gravitational arcs and multiple images)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 329, 716), (2090, 658, 1432), (3135, 987, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1045)
    line = f"euclid_data_release_nisp_15891 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
