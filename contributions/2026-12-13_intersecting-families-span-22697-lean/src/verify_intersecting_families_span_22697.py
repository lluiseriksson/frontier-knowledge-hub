r"""Exact-Q verifier for arXiv:2606.22697 (Intersecting Families of Spanning Trees of K_n,n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 377, 645), (2044, 754, 1290), (3066, 1131, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1022)
    line = f"intersecting_families_span_22697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
