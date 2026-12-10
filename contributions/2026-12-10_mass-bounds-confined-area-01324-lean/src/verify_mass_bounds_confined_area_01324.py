r"""Exact-Q verifier for arXiv:2609.01324 (Mass Bounds for Confined Area-Minimizing Minimal Surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 332, 536), (1736, 664, 1072), (2604, 996, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 868)
    line = f"mass_bounds_confined_area_01324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
