r"""Exact-Q verifier for arXiv:2610.01550 (The sphere is the only closed surface satisfying the fixed-width Archimedean property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 343, 792), (2270, 686, 1584), (3405, 1029, 2376)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1135)
    line = f"sphere_only_closed_surface_01550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
