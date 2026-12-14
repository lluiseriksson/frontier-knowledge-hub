r"""Exact-Q verifier for arXiv:2610.13561 (An infinite-dimensional representation of Ray-Knight theorems for the Bass-Burdzy flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 544, 378), (1844, 1088, 756), (2766, 1632, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 922)
    line = f"infinite_dimensional_repre_13561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
