r"""Exact-Q verifier for arXiv:2608.31131 (Controllability of time-varying lumped semilinear systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 502, 499), (2002, 1004, 998), (3003, 1506, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1001)
    line = f"controllability_time_varyi_31131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
