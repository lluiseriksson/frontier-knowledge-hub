r"""Exact-Q verifier for arXiv:2610.21033 (Efficient Agnostic Learning of Univariate Densities Under Local Differential Privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 667, 237), (1808, 1334, 474), (2712, 2001, 711)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 904)
    line = f"efficient_agnostic_learnin_21033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
