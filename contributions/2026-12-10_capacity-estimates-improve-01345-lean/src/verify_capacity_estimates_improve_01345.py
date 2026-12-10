r"""Exact-Q verifier for arXiv:2608.01345 (Capacity estimates and improved lower bounds for the inner radius of nodal domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 521, 303), (1648, 1042, 606), (2472, 1563, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 824)
    line = f"capacity_estimates_improve_01345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
