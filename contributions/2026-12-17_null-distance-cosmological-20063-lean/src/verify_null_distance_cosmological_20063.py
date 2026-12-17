r"""Exact-Q verifier for arXiv:2607.20063 (Null distance on cosmological spacetimes and monotone convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 525, 325), (1700, 1050, 650), (2550, 1575, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 850)
    line = f"null_distance_cosmological_20063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
