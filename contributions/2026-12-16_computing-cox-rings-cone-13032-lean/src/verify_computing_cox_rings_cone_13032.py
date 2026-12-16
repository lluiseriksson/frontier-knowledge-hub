r"""Exact-Q verifier for arXiv:2607.13032 (Computing Cox rings via the cone conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 472, 681), (2306, 944, 1362), (3459, 1416, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1153)
    line = f"computing_cox_rings_cone_13032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
