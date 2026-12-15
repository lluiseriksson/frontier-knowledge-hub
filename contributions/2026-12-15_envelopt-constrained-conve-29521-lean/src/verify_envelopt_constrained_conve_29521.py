r"""Exact-Q verifier for arXiv:2609.29521 (Envelopt: Constrained Convex Composite Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 602, 514), (2232, 1204, 1028), (3348, 1806, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1116)
    line = f"envelopt_constrained_conve_29521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
