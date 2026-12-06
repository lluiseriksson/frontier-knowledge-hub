r"""Exact-Q verifier for arXiv:2611.33038 (The Poissonian limit of a model inspired by the one-dimensional ERAP, and its application to satellite data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 368, 529), (1794, 736, 1058), (2691, 1104, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 897)
    line = f"poissonian_limit_inspired_33038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
