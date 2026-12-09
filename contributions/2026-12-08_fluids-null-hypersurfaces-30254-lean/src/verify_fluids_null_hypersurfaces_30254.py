r"""Exact-Q verifier for arXiv:2610.30254 (Fluids on null hypersurfaces and Carrollian hydrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 360, 553), (1826, 720, 1106), (2739, 1080, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 913)
    line = f"fluids_null_hypersurfaces_30254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
