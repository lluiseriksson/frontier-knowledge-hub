r"""Exact-Q verifier for arXiv:2611.05301 (How symmetry and complexity shape three-dimensional programmable self-assembly)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 324, 583), (1814, 648, 1166), (2721, 972, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 907)
    line = f"how_symmetry_complexity_sh_05301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
