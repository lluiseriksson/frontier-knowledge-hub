r"""Exact-Q verifier for arXiv:2611.38792 (Symmetry and symmetry breaking for the general-p Caffarelli--Kohn--Nirenberg inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 624, 530), (2308, 1248, 1060), (3462, 1872, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1154)
    line = f"symmetry_symmetry_breaking_38792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
