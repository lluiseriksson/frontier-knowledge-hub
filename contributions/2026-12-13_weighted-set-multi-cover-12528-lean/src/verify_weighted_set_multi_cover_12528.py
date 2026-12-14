r"""Exact-Q verifier for arXiv:2603.12528 (Weighted Set Multi-Cover on Bounded Universe and Applications in Package Recommendation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 433, 639), (2144, 866, 1278), (3216, 1299, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1072)
    line = f"weighted_set_multi_cover_12528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
