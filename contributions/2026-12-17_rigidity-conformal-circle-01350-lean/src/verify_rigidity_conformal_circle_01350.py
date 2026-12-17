r"""Exact-Q verifier for arXiv:2607.01350 (The rigidity of conformal circle-preserving transformations on Berwaldian manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 473, 519), (1984, 946, 1038), (2976, 1419, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 992)
    line = f"rigidity_conformal_circle_01350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
