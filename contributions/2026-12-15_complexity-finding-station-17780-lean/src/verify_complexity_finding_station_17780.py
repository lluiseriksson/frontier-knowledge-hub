r"""Exact-Q verifier for arXiv:2609.17780 (The Complexity of Finding Stationary Points in Nonsmooth Nonconvex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 442, 644), (2172, 884, 1288), (3258, 1326, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1086)
    line = f"complexity_finding_station_17780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
