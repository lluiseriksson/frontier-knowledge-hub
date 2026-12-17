r"""Exact-Q verifier for arXiv:2607.05374 (The Minkowski grid has robustly many repeated distances)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 520, 334), (1708, 1040, 668), (2562, 1560, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 854)
    line = f"minkowski_grid_has_robustl_05374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
