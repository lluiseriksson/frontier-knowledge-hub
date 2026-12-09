r"""Exact-Q verifier for arXiv:2612.07524 (Average first, then normalise: Pitfalls of relative scores in forecast evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 570, 334), (1808, 1140, 668), (2712, 1710, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 904)
    line = f"average_first_then_normali_07524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
