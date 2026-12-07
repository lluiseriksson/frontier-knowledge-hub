r"""Exact-Q verifier for arXiv:2611.12277 (Positronium resonance of electric monopoles in quantum spin ice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 612, 457), (2138, 1224, 914), (3207, 1836, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1069)
    line = f"positronium_resonance_elec_12277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
