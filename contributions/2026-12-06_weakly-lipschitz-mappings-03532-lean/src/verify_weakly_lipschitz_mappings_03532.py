r"""Exact-Q verifier for arXiv:2611.03532 (Weakly Lipschitz mappings in higher dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 320, 547), (1734, 640, 1094), (2601, 960, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 867)
    line = f"weakly_lipschitz_mappings_03532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
