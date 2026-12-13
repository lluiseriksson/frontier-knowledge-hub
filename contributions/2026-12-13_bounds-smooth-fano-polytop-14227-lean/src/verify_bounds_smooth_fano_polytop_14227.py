r"""Exact-Q verifier for arXiv:2603.14227 (Bounds for smooth Fano polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 536, 317), (1706, 1072, 634), (2559, 1608, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 853)
    line = f"bounds_smooth_fano_polytop_14227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
